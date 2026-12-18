"""Strategy Pattern untuk memilih algoritma pengurutan mobil."""

from abc import ABC, abstractmethod

from algorithms.insertion_sort import insertion_sort
from algorithms.merge_sort import merge_sort


class SortingStrategy(ABC):
    @abstractmethod
    def sort(self, data, ascending=True):
        """Urutkan list mobil berdasarkan selling_price."""


class InsertionSortStrategy(SortingStrategy):
    def sort(self, data, ascending=True):
        return insertion_sort(data, ascending)


class MergeSortStrategy(SortingStrategy):
    def sort(self, data, ascending=True):
        return merge_sort(data, ascending)


class SortingContext:
    def __init__(self, strategy):
        self.strategy = strategy

    def set_strategy(self, strategy):
        self.strategy = strategy

    def sort(self, data, ascending=True):
        return self.strategy.sort(data, ascending)
