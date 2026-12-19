"""Tests for `dem` package."""


def test_import() -> None:
    """Tests that `DEM` can be imported."""
    # arrange
    # act
    from arma3_offline_map_lib.grad_meh import DEM

    # assert
    assert DEM
