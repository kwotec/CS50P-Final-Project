import pytest
from project import (
    calculate_npv,
    calculate_profitability_index,
    recommend_project,
)


def test_calculate_npv():
    assert calculate_npv(1000, 0, [500, 500]) == 0.0
    assert calculate_npv(1000, 10, [600, 600]) == 41.32
    with pytest.raises(ValueError):
        calculate_npv(-500, 10, [300,300])
    with pytest.raises(ValueError):
        calculate_npv(1000, 10, [])

def test_calculate_profitability_index():
    assert calculate_profitability_index(41.32, 1000) == 1.04
    assert calculate_profitability_index(0, 1000) == 1.0
    with pytest.raises(ValueError):
        calculate_profitability_index(100,0)


def test_recommend_project():
    assert recommend_project(41.32) == "Accept (creates value)"
    assert recommend_project(-25.0) == "Reject (destroys value)"
    assert recommend_project(0.0) == "Indifferent (breaks even)"

