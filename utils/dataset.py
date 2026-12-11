
import csv
from pathlib import Path

DATASET_PATH = (
    Path(__file__).resolve().parent.parent
    / "dataset"
    / "cars.csv"
)


def load_dataset():
    cars = []

    with open(DATASET_PATH, mode="r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            car = {
                "name": row["name"],
                "year": int(row["year"]),
                "selling_price": int(row["selling_price"]),
                "fuel": row["fuel"],
                "transmission": row["transmission"]
            }

            cars.append(car)

    return cars
