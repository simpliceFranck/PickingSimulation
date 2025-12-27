from typing import Dict, List, Tuple

Coord = Tuple[int, int]


class OrderDistance:

    @staticmethod
    def manhattan(a: Coord, b: Coord) -> int:
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    @staticmethod
    def nearest_neighbor_route(
        order: List[str],
        items_pos: Dict[str, Coord],
        depot: Coord = (0, 0),
    ) -> List[str]:
        remaining = set(order)
        cur = depot
        route = []

        while remaining:
            nxt = min(
                remaining,
                key=lambda s: OrderDistance.manhattan(cur, items_pos[s]),
            )
            route.append(nxt)
            remaining.remove(nxt)
            cur = items_pos[nxt]

        return route

    def order_distance(
        self,
        order: List[str],
        items_pos: Dict[str, Coord],
        depot: Coord = (0, 0),
        route: List[str] | None = None,
    ) -> int:

        if not order:
            return 0

        if route is None:
            route = self.nearest_neighbor_route(order, items_pos, depot)

        dist = 0
        cur = depot

        for sku in route:
            nxt = items_pos[sku]
            dist += self.manhattan(cur, nxt)
            cur = nxt

        return dist + self.manhattan(cur, depot)