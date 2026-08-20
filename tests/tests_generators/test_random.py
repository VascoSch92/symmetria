from itertools import islice

import pytest

from symmetria import Permutation, random, random_generator, random_permutation

ALGORITHMS = ["random", "fisher-yates", "sattolo", "sorting"]
TEST_RANDOM_EXCEPTIONS = [
    (13, "random", TypeError, "The parameter `algorithm`"),
    ("test", 3, ValueError, "The given algorithm"),
    ("random", "test", TypeError, "The parameter `degree`"),
    ("random", 0, ValueError, "The parameter `degree` must be a non-zero positive integer"),
]


@pytest.mark.parametrize(
    argnames="algorithm, degree, error, msg",
    argvalues=TEST_RANDOM_EXCEPTIONS,
    ids=[f"symmetria.random_permutation({a}, {d})" for a, d, _, _ in TEST_RANDOM_EXCEPTIONS],
)
def test_random_permutation_exceptions(algorithm, degree, error, msg) -> None:
    with pytest.raises(error, match=msg):
        _ = random_permutation(degree=degree, algorithm=algorithm)


@pytest.mark.parametrize(
    argnames="algorithm, degree, error, msg",
    argvalues=TEST_RANDOM_EXCEPTIONS,
    ids=[f"symmetria.random_generator({a}, {d})" for a, d, _, _ in TEST_RANDOM_EXCEPTIONS],
)
def test_random_generator_exceptions(algorithm, degree, error, msg) -> None:
    with pytest.raises(error, match=msg):
        _ = random_generator(degree=degree, algorithm=algorithm)


@pytest.mark.parametrize(argnames="algorithm", argvalues=ALGORITHMS)
@pytest.mark.parametrize(argnames="degree", argvalues=[1, 2, 5, 10])
def test_random_permutation(algorithm, degree) -> None:
    permutation = random_permutation(degree=degree, algorithm=algorithm)

    assert isinstance(permutation, Permutation)
    assert permutation.degree() == degree
    assert sorted(permutation.image) == list(range(1, degree + 1))


@pytest.mark.parametrize(argnames="degree", argvalues=[2, 5, 10])
def test_random_sattolo_is_a_full_cycle(degree) -> None:
    sattolo = random_permutation(degree=degree, algorithm="sattolo")

    assert sattolo.cycle_type() == (degree,)


@pytest.mark.parametrize(argnames="algorithm", argvalues=ALGORITHMS)
def test_random_generator(algorithm) -> None:
    generator = random_generator(degree=3, algorithm=algorithm)

    for permutation in islice(generator, 3):
        assert isinstance(permutation, Permutation)
        assert permutation.degree() == 3
        assert sorted(permutation.image) == [1, 2, 3]


def test_random_is_deprecated() -> None:
    with pytest.warns(PendingDeprecationWarning):
        random(degree=3, algorithm="sattolo")
