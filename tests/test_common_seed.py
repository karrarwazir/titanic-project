"""Tests for experiments/common/seed.py: same seed, same random draws."""

import random

import pytest

from common.seed import set_seed


def test_same_seed_gives_same_python_draws():
    set_seed(42)
    first = [random.random() for _ in range(5)]
    set_seed(42)
    second = [random.random() for _ in range(5)]
    assert first == second


def test_different_seed_gives_different_draws():
    set_seed(42)
    first = [random.random() for _ in range(5)]
    set_seed(43)
    second = [random.random() for _ in range(5)]
    assert first != second


def test_same_seed_gives_same_numpy_draws():
    # Skipped until numpy is installed (milestone 4).
    np = pytest.importorskip("numpy")
    set_seed(42)
    first = np.random.rand(5)
    set_seed(42)
    second = np.random.rand(5)
    assert (first == second).all()
