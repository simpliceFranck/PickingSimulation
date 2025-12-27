from textwrap import dedent

from PickingSimulation.picking_simulation import PickingSimulation
from PickingSimulation.generate_data import DataGenerator

if __name__ == "__main__":
    generator = DataGenerator()
    sim = PickingSimulation(
        items_file="items.csv",
        orders_file="orders.csv",
        batch_size=3,
        n_pickers=5,
        depot=(0, 0),
        generator=generator
    )

    results = sim.run()

    print("Résultats de la simulation")
    print("==========================")
    print(f"Distance totale : {results['total_distance']}")
    print(f"Nombre de lots  : {results['n_batches']}")

    for p in results["picker_stats"]:
        print(dedent(f"""
            Picker {p['picker']} :
            Distance = {p['distance']} 
            Tournées = {p['n_trips']}"""))