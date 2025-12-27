import csv
import random


class DataGenerator:

    def __init__(
        self,
        items_file=r"data\items.csv",
        orders_file=r"data\orders.csv",
        n_items=50,
        n_orders=200,
        max_x=20,
        max_y=20,
        max_items_per_order=10,
    ):
        self.items_file = items_file
        self.orders_file = orders_file
        self.n_items = n_items
        self.n_orders = n_orders
        self.max_x = max_x
        self.max_y = max_y
        self.max_items_per_order = max_items_per_order

        self.skus = [f"SKU-{i:04d}" for i in range(1, self.n_items + 1)]
        self.items = {}

    def generate_items(self):
        with open(self.items_file, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["sku", "x", "y"])
            for sku in self.skus:
                x = random.randint(1, self.max_x)
                y = random.randint(1, self.max_y)
                self.items[sku] = (x, y)
                writer.writerow([sku, x, y])
        return self.items_file

    def generate_orders(self):
        with open(self.orders_file, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["order_id", "items"])
            for j in range(1, self.n_orders + 1):
                k = random.randint(1, self.max_items_per_order)
                picks = random.sample(self.skus, k)
                writer.writerow([f"ORD-{j:06d}", ";".join(picks)])
        return self.orders_file

    def run_generator(self):
        """
        on a relié implicitement generate_orders() à self.skus, mais pas à generate_items().
        Pour plus de robustesse : documenter ou forcer l'ordre via une méthode run()
        """
        return self.generate_items(), self.generate_orders()