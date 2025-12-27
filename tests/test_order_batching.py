from PickingSimulation.order_batching import OrderBatching

def test_batch_orders_greedy():
    orders = {
        "ORD-1": ["A", "B"],
        "ORD-2": ["C"],
        "ORD-3": ["D", "E", "F"]
    }
    batches = OrderBatching.batch_orders_greedy(orders, batch_size=2)
    # Tous les orders doivent être présents
    orders_flat = [oid for batch in batches for oid in batch]
    assert set(orders_flat) == set(orders.keys())
    # Pas plus de batch_size par batch
    assert all(len(batch) <= 2 for batch in batches)