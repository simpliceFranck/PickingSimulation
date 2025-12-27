import pytest
import os
from PickingSimulation.read_items_and_orders import DataReader

def test_read_items_file_not_found(tmp_path):
    missing_file = tmp_path / "missing_items.csv"
    reader = DataReader(str(missing_file), str(tmp_path / "orders.csv"))
    with pytest.raises(FileNotFoundError) as e:
        reader.read_items()
    assert str(missing_file) in str(e.value)

def test_read_orders_file_not_found(tmp_path):
    missing_file = tmp_path / "missing_orders.csv"
    reader = DataReader(str(tmp_path / "items.csv"), str(missing_file))
    with pytest.raises(FileNotFoundError) as e:
        reader.read_orders()
    assert str(missing_file) in str(e.value)

def test_read_items_missing_column(tmp_path):
    items_file = tmp_path / "items.csv"
    with open(items_file, "w") as f:
        f.write("wrong,x,y\nSKU1,1,2\n")
    reader = DataReader(str(items_file), str(tmp_path / "orders.csv"))
    with pytest.raises(ValueError) as e:
        reader.read_items()
    assert "Missing column" in str(e.value)

def test_read_orders_missing_column(tmp_path):
    orders_file = tmp_path / "orders.csv"
    with open(orders_file, "w") as f:
        f.write("wrong,items\nORD1,SKU1\n")
    reader = DataReader(str(tmp_path / "items.csv"), str(orders_file))
    with pytest.raises(ValueError) as e:
        reader.read_orders()
    assert "Missing column" in str(e.value)

def test_read_items_invalid_value(tmp_path):
    items_file = tmp_path / "items.csv"
    with open(items_file, "w") as f:
        f.write("sku,x,y\nSKU1,not_an_int,2\n")
    reader = DataReader(str(items_file), str(tmp_path / "orders.csv"))
    with pytest.raises(ValueError) as e:
        reader.read_items()
    assert "Invalid value" in str(e.value)