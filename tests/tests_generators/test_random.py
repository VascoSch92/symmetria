import pytest

from symmetria import Permutation, random_generator, random_permutation

SUPPORTED_ALGORITHMS = ["random", "fisher-yates", "sattolo", "sorting"]


@pytest.mark.parametrize(
    argnames="algorithm, degree",
    argvalues=[(algorithm, degree) for algorithm in SUPPORTED_ALGORITHMS for degree in range(1, 11)],
    ids=[f"random_permutation({a}, {d})" for a in SUPPORTED_ALGORITHMS for d in range(1, 11)],
)
def test_random_permutation(algorithm, degree) -> None:
    permutation = random_permutation(degree=degree, algorithm=algorithm)
    assert isinstance(permutation, Permutation)
    assert permutation.degree() == degree
    assert sorted(permutation.image) == list(range(1, degree + 1))


@pytest.mark.parametrize(
    argnames="degree",
    argvalues=list(range(1, 11)),
    ids=[f"random_permutation(sattolo, {d})" for d in range(1, 11)],
)
def test_sattolo_cycle(degree) -> None:
    """Sattolo's algorithm always generates a permutation consisting of a single cycle of full length."""
    permutation = random_permutation(degree=degree, algorithm="sattolo")
    assert permutation.cycle_type() == (degree,)


@pytest.mark.parametrize(
    argnames="algorithm, degree",
    argvalues=[(algorithm, degree) for algorithm in SUPPORTED_ALGORITHMS for degree in range(1, 6)],
    ids=[f"random_generator({a}, {d})" for a in SUPPORTED_ALGORITHMS for d in range(1, 6)],
)
def test_random_generator(algorithm, degree) -> None:
    generator = random_generator(degree=degree, algorithm=algorithm)
    for _ in range(5):
        permutation = next(generator)
        assert isinstance(permutation, Permutation)
        assert permutation.degree() == degree
        assert sorted(permutation.image) == list(range(1, degree + 1))


@pytest.mark.parametrize(
    argnames="algorithm, degree, error, msg",
    argvalues=[
        (
            "not-an-algorithm",
            3,
            ValueError,
            r"The given algorithm \(not-an-algorithm\) is not supported.",
        ),
        (42, 3, TypeError, "The parameter `algorithm` must be of type string"),
        ("random", 0, ValueError, "The parameter `degree` must be a non-zero positive integer"),
        ("random", "3", TypeError, "The parameter `degree` must be of type int"),
    ],
    ids=["unsupported-algorithm", "wrong-algorithm-type", "wrong-degree", "wrong-degree-type"],
)
def test_random_permutation_exceptions(algorithm, degree, error, msg) -> None:
    with pytest.raises(error, match=msg):
        _ = random_permutation(degree=degree, algorithm=algorithm)
    with pytest.raises(error, match=msg):
        _ = random_generator(degree=degree, algorithm=algorithm)
