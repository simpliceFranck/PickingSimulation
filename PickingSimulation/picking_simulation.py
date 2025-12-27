from typing import Dict, List, Tuple

from PickingSimulation.order_distance import OrderDistance
from PickingSimulation.order_batching import OrderBatching
from PickingSimulation.read_items_and_orders import DataReader

Coord = Tuple[int, int]


class PickingSimulation:
    """
    Orchestrateur de la simulation de picking.
    """
    def __init__(
        self,
        items_file: str,
        orders_file: str,
        batch_size: int = 3,
        n_pickers: int = 4,
        depot: Coord = (0, 0),
        generator=None
    ):
        self.batch_size = batch_size
        self.n_pickers = n_pickers
        self.depot = depot
        self.generator = generator

        # Génération des données
        items_file, orders_file = generator.run_generator()

        # Lecture des données (UNE seule fois)
        reader = DataReader(items_file, orders_file)
        self.items: Dict[str, Coord] = reader.read_items()
        self.orders: Dict[str, List[str]] = reader.read_orders()

        # Données calculées
        self.batches: List[List[str]] = []
        self.picker_trips: List[List[List[str]]] = []

    # ---------- Étape 1 : batching ----------
    def _batch_orders(self) -> None:
        self.batches = OrderBatching.batch_orders_greedy(
            self.orders,
            self.batch_size,
        )

    # ---------- Étape 2 : assignation ----------
    def _assign_batches(self) -> None:
        self.picker_trips = [[] for _ in range(self.n_pickers)]

        for i, batch in enumerate(self.batches):
            picker_id = i % self.n_pickers
            self.picker_trips[picker_id].append(batch)

    # ---------- Étape 3 : calcul des statistiques ----------
    def _compute_picker_stats(self):
        picker_stats = []
        total_distance = 0

        for pid, trips in enumerate(self.picker_trips):
            dist_picker = 0

            for trip in trips:
                # Rassembler tous les SKU de la tournée
                trip_skus: List[str] = []
                for oid in trip:
                    trip_skus.extend(self.orders[oid])

                # Calcul de la route et de la distance
                route = OrderDistance.nearest_neighbor_route(
                    trip_skus, self.items, self.depot
                )
                d = OrderDistance().order_distance(
                    trip_skus, self.items, self.depot, route
                )
                dist_picker += d

            picker_stats.append(
                {
                    "picker": pid,
                    "distance": dist_picker,
                    "n_trips": len(trips),
                }
            )
            total_distance += dist_picker

        return picker_stats, total_distance

    # ---------- API publique ----------
    def run(self):
        """
        Lance la simulation complète.
        """
        self._batch_orders()
        self._assign_batches()
        picker_stats, total_distance = self._compute_picker_stats()

        return {
            "total_distance": total_distance,
            "picker_stats": picker_stats,
            "n_batches": len(self.batches),
        }