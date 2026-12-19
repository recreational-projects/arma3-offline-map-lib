# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project tries to adhere to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).


## [0.16.1] - 2026-12-19

### Changed

- Docs: Publish site on tag instead of release

### Fixed

- `grad_meh/geojson` missing from API, docs site


## [0.16.0] - 2026-12-10

### Added

- Explicit public API with `__all__`
- Improve docstrings
- Improved support for Python 3.15

### Changed

- Replace pre-commit with prek for pre-commit checks
- Build: require `msgspec` >= 0.22.0, numpy >= 2.5.5 for Python 3.15 support/wheels availability


## [0.15.0] - 2026-12-02

### Added

- Vendored complete `msgspec` GeoJSON implementation as `vendored/msgspec_geojson.py`

### Changed

- Update indirect dependency pillow


## [0.14.0] - 2026-10-21

### Added

- `grad_meh.geojson`: Improve GeoJSON decode error handling

### Changed

- Update dev/build/CI dependencies, indirect dependency virtualenv


## [0.13.0] - 2026-10-05

### Added

- Ensure `grad_meh.metadata.Metadata` `version` is `str`, for compatibility with older `gruppe-adler/grad_meh` data

### Fixed

- `grad_meh.metadata.Metadata` `color_outside` wasn't optional


## [0.12.0] - 2026-09-19

Initial documented release


[0.16.1]: https://github.com/recreational-projects/arma3-offline-map-lib/compare/v0.16.0..v0.16.1
[0.16.0]: https://github.com/recreational-projects/arma3-offline-map-lib/compare/v0.15.0..v0.16.0
[0.15.0]: https://github.com/recreational-projects/arma3-offline-map-lib/compare/v0.14.0..v0.15.0
[0.14.0]: https://github.com/recreational-projects/arma3-offline-map-lib/compare/v0.13.0..v0.14.0
[0.13.0]: https://github.com/recreational-projects/arma3-offline-map-lib/compare/v0.12.0..v0.13.0
[0.12.0]: https://github.com/recreational-projects/arma3-offline-map-lib/releases/tag/v0.12.0
