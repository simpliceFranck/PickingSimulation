import os
import pytest
from PickingSimulation.generate_data import DataGenerator

@pytest.fixture
def generator(tmp_path):
    items_file = tmp_path / "items.csv"
    orders_file = tmp_path / "orders.csv"
    return DataGenerator(
        items_file=str(items_file),
        orders_file=str(orders_file),
        n_items=5,
        n_orders=3,
        max_x=10,
        max_y=10,
        max_items_per_order=2,
    )

def test_generate_items(generator):
    file_path = generator.generate_items()
    assert os.path.exists(file_path)
    with open(file_path) as f:
        lines = f.readlines()
    # Vérifie l’entête + lignes générées
    assert lines[0].strip() == "sku,x,y"
    assert len(lines) == generator.n_items + 1

def test_generate_orders(generator):
    generator.generate_items()
    file_path = generator.generate_orders()
    assert os.path.exists(file_path)
    with open(file_path) as f:
        lines = f.readlines()
    assert lines[0].strip() == "order_id,items"
    assert len(lines) == generator.n_orders + 1

def test_run_generator(generator):
    items_file, orders_file = generator.run_generator()
    assert os.path.exists(items_file)
    assert os.path.exists(orders_file)