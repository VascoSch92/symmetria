from random import random, randint, shuffle
from typing import Generator

from symmetria import Permutation


def _random_shuffle(permutation: list[int]) -> Permutation:
    """Private method to generate a random permutation using the random module of Python."""
    shuffle(permutation)
    return Permutation(*permutation)


def _random_shuffle_generator(degree: int) -> Generator[Permutation, None, None]:
    """Private method to generate random permutations using the random module of Python."""
    permutation = list(range(1, degree + 1))
    while True:
        yield _random_shuffle(permutation=permutation)


def _fisher_yates_shuffle(permutation: list[int]) -> Permutation:
    """Private method to generate a random permutation using the Fisher-Yates shuffle."""
    n = len(permutation)
    for i in range(n - 1, 0, -1):
        j = randint(0, i)
        permutation[i], permutation[j] = permutation[j], permutation[i]
    return Permutation(*permutation)


def _fisher_yates_shuffle_generator(degree: int) -> Generator[Permutation, None, None]:
    """Private method to generate random permutations using the Fisher-Yates shuffle."""
    permutation = list(range(1, degree + 1))
    while True:
        yield _fisher_yates_shuffle(permutation=permutation)


def _sattolo_cycle(permutation: list[int]) -> Permutation:
    """Private method to generate a random permutation using the Sattolo's algorithm.

    Recall that the Sattolo's algorithm always generates a cyclic permutation, i.e., a permutation
    consisting of a single cycle of full length.
    """
    n = len(permutation)
    for i in range(n - 1, 0, -1):
        j = randint(0, i - 1)
        permutation[i], permutation[j] = permutation[j], permutation[i]
    return Permutation(*permutation)


def _sattolo_cycle_generator(degree: int) -> Generator[Permutation, None, None]:
    """Private method to generate random permutations using the Sattolo's algorithm."""
    permutation = list(range(1, degree + 1))
    while True:
        yield _sattolo_cycle(permutation=permutation)


def _sorting_method(permutation: list[int]) -> Permutation:
    """Private method to generate a random permutation using the sorting method.

    Recall that the sorting method assigns a random key to every entry of the permutation,
    and then sorts the entries according to their keys.
    """
    keys = [random() for _ in range(len(permutation))]
    return Permutation(*[entry for _, entry in sorted(zip(keys, permutation))])


def _sorting_method_generator(degree: int) -> Generator[Permutation, None, None]:
    """Private method to generate random permutations using the sorting method."""
    permutation = list(range(1, degree + 1))
    while True:
        yield _sorting_method(permutation=permutation)
