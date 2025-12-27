import csv
from typing import Dict, List, Tuple


class DataReader:

    def __init__(self, items_file: str, orders_file: str):
        self.items_file = items_file
        self.orders_file = orders_file

    def read_items(self) -> Dict[str, Tuple[int, int]]:
        items = {}
        try:
            with open(self.items_file, encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    items[row["sku"]] = (int(row["x"]), int(row["y"]))
        except FileNotFoundError:
            raise FileNotFoundError(f"File not found: {self.items_file}")
        except KeyError as e:
            raise ValueError(f"Missing column in items file: {e}")
        except ValueError as e:
            raise ValueError(f"Invalid value in items file: {e}")
        return items

    def read_orders(self) -> Dict[str, List[str]]:
        orders = {}
        try:
            with open(self.orders_file, encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    orders[row["order_id"]] = (
                        row["items"].split(";") if row["items"] else []
                    )
        except FileNotFoundError:
            raise FileNotFoundError(f"File not found: {self.orders_file}")
        except KeyError as e:
            raise ValueError(f"Missing column in orders file: {e}")
        return orders