import pytest
from PickingSimulation.read_items_and_orders import DataReader

@pytest.fixture
def tmp_csv(tmp_path):
    items_file = tmp_path / "items.csv"
    orders_file = tmp_path / "orders.csv"

    with open(items_file, "w") as f:
        f.write("sku,x,y\nSKU-1,1,2\nSKU-2,3,4\n")
    with open(orders_file, "w") as f:
        f.write("order_id,items\nORD-1,SKU-1;SKU-2\nORD-2,SKU-2\n")
    return str(items_file), str(orders_file)

def test_read_items(tmp_csv):
    reader = DataReader(*tmp_csv)
    items = reader.read_items()
    assert items == {"SKU-1": (1, 2), "SKU-2": (3, 4)}

def test_read_orders(tmp_csv):
    reader = DataReader(*tmp_csv)
    orders = reader.read_orders()
    assert orders == {"ORD-1": ["SKU-1", "SKU-2"], "ORD-2": ["SKU-2"]}