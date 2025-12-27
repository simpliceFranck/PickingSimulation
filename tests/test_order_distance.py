from PickingSimulation.order_distance import OrderDistance

def test_manhattan():
    assert OrderDistance.manhattan((0,0),(1,2)) == 3

def test_nearest_neighbor_route():
    items_pos = {"A": (0,1), "B": (2,0), "C": (1,1)}
    order = ["A", "B", "C"]
    route = OrderDistance.nearest_neighbor_route(order, items_pos)
    assert set(route) == set(order)

def test_order_distance():
    items_pos = {"A": (0,1), "B": (2,0), "C": (1,1)}
    od = OrderDistance()
    dist = od.order_distance(["A","B","C"], items_pos, depot=(0,0))
    assert dist >= 0
    # cas vide
    assert od.order_distance([], items_pos) == 0