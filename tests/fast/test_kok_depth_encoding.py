"""Hover payload keeps native solver values, not values guessed from coloured previews."""

import numpy as np
import pytest

from scripts.analyze_kok_triton_research import sparse_depth_cells


def test_native_encoding_keeps_positive_values_below_colour_threshold():
    values = np.array([[0, .000001, .04], [.1, 2.345678, 0]], dtype=np.float32)
    encoded = dict(sparse_depth_cells(values))
    assert encoded == {1: .000001, 2: .04, 3: .1, 4: 2.345678}
    assert 0 not in encoded and 5 not in encoded


def test_verified_all_zero_grid_has_empty_sparse_payload():
    assert sparse_depth_cells(np.zeros((2, 3), dtype=np.float32)) == []


@pytest.mark.parametrize("values", [np.array([1]), np.array([[float("nan")]]),
                                   np.array([[float("inf")]]), np.array([[-1]])])
def test_invalid_or_missing_values_are_not_encoded_as_zero(values):
    with pytest.raises(ValueError, match="complete finite nonnegative"):
        sparse_depth_cells(values)
