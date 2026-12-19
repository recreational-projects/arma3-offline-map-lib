"""Tests for `geojson` package."""


def test_import() -> None:
    """Tests that members can be imported."""
    # arrange
    # act
    from arma3_offline_map_lib.grad_meh.geojson import (
        Feature,
        Position,
        geojson_gz_files_in_dir,
    )

    # assert
    assert Feature
    assert Position
    assert geojson_gz_files_in_dir
