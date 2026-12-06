"""Provides an interface for Arma 3 location GeoJSON-like data
exported by [`gruppe-adler/grad_meh`](https://github.com/gruppe-adler/grad_meh).

Ref: https://github.com/gruppe-adler/grad_meh/blob/master/docs/geojson_spec.md.
"""

from .geojson import Feature, Position, geojson_gz_files_in_dir

__all__ = ["Feature", "Position", "geojson_gz_files_in_dir"]
