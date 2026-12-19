"""Pengujian Merge Sort, Strategy Pattern, dan kondisi data."""

import unittest

from algorithms.merge_sort import merge_sort
from algorithms.strategy import InsertionSortStrategy, MergeSortStrategy, SortingContext
from utils.data_cases import prepare_data
from utils.dataset import load_dataset


class MergeSortTests(unittest.TestCase):
    def test_empty_singleton_and_duplicates_both_directions(self):
        cases = [[], [{"selling_price": 7, "id": "A"}],
                 [{"selling_price": 2, "id": "A"},
                  {"selling_price": 1, "id": "B"},
                  {"selling_price": 2, "id": "C"},
                  {"selling_price": 1, "id": "D"}]]
        for data in cases:
            for ascending in (True, False):
                with self.subTest(n=len(data), ascending=ascending):
                    copied = data.copy()
                    result = merge_sort(copied, ascending)
                    self.assertIs(result, copied)
                    self.assertEqual(result, sorted(data, key=lambda x: x["selling_price"],
                                                    reverse=not ascending))

    def test_dataset_both_directions(self):
        cars = load_dataset()[:1000]
        for ascending in (True, False):
            self.assertEqual(merge_sort(cars.copy(), ascending),
                             sorted(cars, key=lambda x: x["selling_price"],
                                    reverse=not ascending))

    def test_strategy_switch(self):
        cars = load_dataset()[:100]
        context = SortingContext(InsertionSortStrategy())
        for strategy in (InsertionSortStrategy(), MergeSortStrategy()):
            context.set_strategy(strategy)
            for ascending in (True, False):
                self.assertEqual(context.sort(cars.copy(), ascending),
                                 sorted(cars, key=lambda x: x["selling_price"],
                                        reverse=not ascending))

    def test_nearly_sorted_reproducible(self):
        cars = load_dataset()
        first = prepare_data(cars, 100, "Hampir Terurut", seed=42)
        second = prepare_data(cars, 100, "Hampir Terurut", seed=42)
        self.assertEqual(first, second)
        self.assertCountEqual([id(car) for car in first],
                              [id(car) for car in cars[:100]])
        self.assertEqual(merge_sort(first.copy()),
                         sorted(first, key=lambda x: x["selling_price"]))


if __name__ == "__main__":
    unittest.main()
