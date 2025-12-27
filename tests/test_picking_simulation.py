from unittest.mock import MagicMock, patch
from PickingSimulation.picking_simulation import PickingSimulation

def test_init_with_generator():
    fake_generator = MagicMock()
    fake_generator.run_generator.return_value = ("items.csv", "orders.csv")

    fake_reader = MagicMock()
    fake_reader.read_items.return_value = {"SKU-0001": (1, 1)}
    fake_reader.read_orders.return_value = {"ORD-000001": ["SKU-0001"]}

    with patch("picking_simulation.DataReader", return_value=fake_reader):
        sim = PickingSimulation(
            items_file="ignored.csv",
            orders_file="ignored.csv",
            generator=fake_generator
        )

    fake_generator.run_generator.assert_called_once()
    fake_reader.read_items.assert_called_once()
    fake_reader.read_orders.assert_called_once()
    assert sim.items == {"SKU-0001": (1, 1)}
    assert sim.orders == {"ORD-000001": ["SKU-0001"]}

def test_batch_orders():
    sim = PickingSimulation.__new__(PickingSimulation)
    sim.orders = {
        "ORD-1": ["SKU1", "SKU2"],
        "ORD-2": ["SKU3"],
        "ORD-3": ["SKU4", "SKU5", "SKU6"]
    }
    sim.batch_size = 2
    sim._batch_orders()
    orders_flat = [oid for batch in sim.batches for oid in batch]
    assert set(orders_flat) == set(sim.orders.keys())

def test_assign_batches():
    sim = PickingSimulation.__new__(PickingSimulation)
    sim.batches = [["ORD-1"], ["ORD-2"], ["ORD-3"], ["ORD-4"]]
    sim.n_pickers = 2
    sim._assign_batches()
    assert len(sim.picker_trips) == 2
    assert sum(len(trips) for trips in sim.picker_trips) == 4

@patch("picking_simulation.OrderDistance")
def test_compute_picker_stats(mock_distance):
    sim = PickingSimulation.__new__(PickingSimulation)
    sim.orders = {"ORD-1": ["SKU1"], "ORD-2": ["SKU2"]}
    sim.items = {"SKU1": (1, 1), "SKU2": (2, 2)}
    sim.picker_trips = [[["ORD-1"]], [["ORD-2"]]]
    sim.depot = (0, 0)

    instance = mock_distance.return_value
    instance.order_distance.return_value = 10
    mock_distance.nearest_neighbor_route.return_value = ["SKU1"]

    stats, total = sim._compute_picker_stats()
    assert total == 20
    assert len(stats) == 2

@patch.object(PickingSimulation, "_batch_orders")
@patch.object(PickingSimulation, "_assign_batches")
@patch.object(PickingSimulation, "_compute_picker_stats")
def test_run(mock_stats, mock_assign, mock_batch):
    mock_stats.return_value = ([{"picker": 0, "distance": 5, "n_trips": 1}], 5)
    sim = PickingSimulation.__new__(PickingSimulation)
    sim.batches = [["ORD-1"]]
    result = sim.run()
    assert result == {
        "total_distance": 5,
        "picker_stats": [{"picker": 0, "distance": 5, "n_trips": 1}],
        "n_batches": 1,
    }