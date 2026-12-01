"""Provides an interface for Arma 3 object location GeoJSON-like data
exported by [`gruppe-adler/grad_meh`](https://github.com/gruppe-adler/grad_meh).

Ref: https://github.com/gruppe-adler/grad_meh/blob/master/docs/geojson_spec.md.
"""

from __future__ import annotations

import gzip
import logging
from typing import TYPE_CHECKING

import msgspec

from arma3_offline_map_lib.types_ import DictNode
from arma3_offline_map_lib.vendored.msgspec_geojson import (
    LineString,
    MultiPolygon,
    Point,
    Polygon,
)

if TYPE_CHECKING:
    from pathlib import Path


def geojson_gz_files_in_dir(path: Path) -> list[Path]:
    """Return paths for all `*.geojson.gz` files in `path`. Not recursive."""
    return [p for p in list(path.iterdir()) if p.suffixes == [".geojson", ".gz"]]


class Feature(msgspec.Struct, tag=True):
    """GeoJSON-like Feature class."""

    @classmethod
    def list_from_file(cls, path: Path) -> list[Feature]:
        """Return a `list` of `Feature`s from a file (`*.geojson.gz`),
        as exported by `gruppe-adler/grad_meh`.

        NB: These files are gzipped arrays of GeoJSON-like features,
        not GeoJSON compliant files containing `FeatureCollection`s.
        """
        with gzip.open(path, "rt", encoding="utf-8") as file:
            try:
                features = msgspec.json.decode(file.read(), type=list[Feature])
            except msgspec.ValidationError as err:
                err.add_note(f"Error decoding GeoJSON features: {path}.")
                raise msgspec.ValidationError from err

        return features

    properties: DictNode
    geometry: Point | LineString | Polygon | MultiPolygon
    """Subset of GeoJSON `Geometry` types:
    no `MultiPoint`, `MultiLineString`, `GeometryCollection`."""
    _id: str | int | None = None


type Position = tuple[float, float]
"""Planar position with meter units, used similarly to GeoJSON Position.
Order is `y, x`, like GeoJSON longitude, latitude."""

_LOGGER = logging.getLogger(__name__)
