"""Tests for `msgspec_json` module."""


def test_import() -> None:
    """Tests that `msgspec_json` can be imported."""
    # arrange
    # act
    from arma3_offline_map_lib.vendored import msgspec_geojson

    # assert
    assert msgspec_geojson
