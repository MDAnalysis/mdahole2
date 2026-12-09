# Changelog
All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

<!--
The rules for this file:
  * entries are sorted newest-first.
  * summarize sets of changes - don't reproduce every git log comment here.
  * don't ever delete anything.
  * keep the format consistent:
    * do not use tabs but use spaces for formatting
    * 79 char width
    * YYYY-MM-DD date format (following ISO 8601)
  * accompany each entry with github issue/PR number (Issue #xyz)
-->
## [Unreleased]

## [0.7.0] -- 2026-12-08

### Authors
- aminkvh
- orbeckst

### Added
- `create_vmd_surface()` has a `step` keyword to make surfaces for only
  every n-th frame, to keep the VMD file small (Issue #84)
- `create_vmd_surface(per_frame=True)` writes each frame's surface to its
  own file in a new folder, and VMD reads only the frame shown, so long
  trajectories need much less memory in VMD (Issue #84)
  
### Changed
- `create_vmd_surface()` writes the surface file frame by frame, so long
  trajectories no longer need the whole file in memory, and does not
  leave a broken file behind on errors (Issue #84)
  
### Fixed
- `create_vmd_surface()` errors from `sph_process` or `sos_triangle` now
  show the program output and suggest a lower `dot_density`, instead of
  a misleading `PermissionError` (Issue #28)

## [0.6.0] -- 2026-12-07

### Authors
- fiona-naughton
- RubenChM
- jennaswa
- orbeckst
- aminkvh

### Added
- Support for Python 3.14 (Issue #75)
- Tested platforms Linux x86_64 and macOS arm64 (Issue #72)
- `HoleAnalysis` can be run in parallel over frames with the
  `multiprocessing` and `dask` backends (Issue #60)
- `HoleAnalysis.run()` accepts the `frames`, `n_workers`, `n_parts`,
  `backend`, `unsupported_backend` and `progressbar_kwargs` keywords of
  `AnalysisBase.run()`
- Parallel runs without `random_seed` pass a time-of-day seed to HOLE,
  because HOLE on Linux and macOS seeds itself through a temporary file in
  the working directory that parallel HOLE processes would share

### Changed
- Python 3.10 has now been dropped (minimum Python is 3.11) (Issue #75)
- Removed deprecated `util.which` function (PR #67)
- Update CoC (Issue #66)
- MDAnalysis >= 2.8.0 is now required
- matplotlib is only imported when plotting, which makes importing
  mdahole2 (and starting parallel workers) faster

### Fixed
- Long file names are copied instead of symlinked when symlinks
  cannot be created, e.g. on Windows without admin rights or
  Developer Mode; the copies are deleted with the other temporary
  files (Issue #27 and #29)
- Replaced `pkg_resources`, which was removed in setuptools 81, with
  `importlib.resources` to locate data files (PR #71)
- Packaging: use SPDX license expression (requires setuptools >= 77),
  include all subpackages and data files explicitly (Issue #76)
- CI: deployment workflow builds, checks and tests the package
  itself instead of using the MDAnalysis/pypi-deployment action
  (Issue #79)
- CI: set the duecredit citation style so duecredit no longer
  errors at the end of the tests (Issue #78)

## [0.5.0] -- 2024-11-22

### Authors
- IAlibay

### Changed
- Python 3.9 has now been dropped as per SPEC0
- The license has now been changed to LGPLv2.1+

### Added
- Support for Python 3.13

## [0.4.0] -- 2024-01-30

### Authors
<!-- GitHub usernames of contributors to this release -->
- ianmkenney
- IAlibay
- lilyminium

### Added
- Support for Python 3.12 (PR #42)
- mdahole2 confirmed to work on macOS and is now included in CI (PR #35)
- Added and updated documentation (PR #48, Issue #33)
<!-- New added features -->

### Fixed
- Duecredit paths now point to mdahole2
- Updated to modern matplotlib ``get_cmap`` (PR #39)
<!-- Bug fixes -->

### Changed
- Version handling is now handled via versioningit (PR #41)
- Switched to ``shutil.which`` instead of custom function (PR #41)

### Deprecated
<!-- Soon-to-be removed features -->

### Removed
<!-- Removed features -->

## [0.3.0] -- 2023-07-12

### Authors
- ianmkenney

### Changed
- bumped Python support from 3.8+ to 3.9+
- test environment file now points to the conda-forge hole2 binary (#15)
- package name shortened from mdakithole2 to mdahole2 (#21)

## [0.2.0] -- 2023-05-04

The original `MDAnalysis.analysis.hole2` was written by Lily Wang in 2020 and
had been part of MDAnalysis since release 1.0.0,
https://docs.mdanalysis.org/2.6.1/documentation_pages/analysis/hole2.html.
Ian Kenney created the `mdakithole2` MDAKit in 2022, based on the original code
in MDAnalysis. Additional contributors to the original source code are listed
in the AUTHORS.md file.

### Authors
- ianmkenney
- IAlibay

### Added
- the core functionality of hole2-mdakit (and its tests) was implemented
  using the source code from MDAnalysis.analysis.hole2 (PR #1)
- GitHub actions CI workflow (PR #2 #3 #7)
- added historical authors from original source to AUTHORS.md (PR #4)
- documentation deployed to github pages (PR #11)

## Changed

[Unreleased]: https://github.com/MDAnalysis/mdahole2/compare/0.7.0...HEAD
[0.7.0]: https://github.com/MDAnalysis/mdahole2/compare/0.6.0...0.7.0
[0.6.0]: https://github.com/MDAnalysis/mdahole2/compare/0.5.0...0.6.0
[0.5.0]: https://github.com/MDAnalysis/mdahole2/compare/0.4.0...0.5.0
[0.4.0]: https://github.com/MDAnalysis/mdahole2/compare/0.3.0...0.4.0
[0.3.0]: https://github.com/MDAnalysis/mdahole2/compare/0.2.0...0.3.0
[0.2.0]: https://github.com/MDAnalysis/mdahole2/releases/tag/0.2.0
