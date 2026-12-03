# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.3.10] - 2026-12-03

### Changed
- Require scion-sdk 0.14.1. The server starts under the SDK's served-security profile and its owner-approval check.

## [2.3.8] - 2026-11-06

### Fixed
- `get_services`, `get_logbook` and `get_panels` no longer fail on the shapes a live server returns.
- Remove the unreachable action-routed registrars; skills, prompt and source mapping name the typed `home_assistant_*` tools.

## [2.3.7] - 2026-10-30

### Changed
- Require `scion-sdk>=0.6.4,<0.7.0`; `uv.lock` relocked.

## [2.3.5] - 2026-10-26

### Added
- Add the packaged Home Assistant connector development skill and its delivery contract.

## [2.3.4] - 2026-10-24

### Changed
- Central connector migration: requires `agent-connector-sdk>=0.5.4`; server bootstrap, version, containers, ontology artifacts, security scaffold and pre-commit config are provided centrally.

## [Unreleased]

### Added
-

### Changed
-

### Fixed
-

## [0.3.0] - 2026-05-22

### Added
- Robust environment variable configurations in `.env.example` mapping all 17 options.
- Concept Traceability docstrings and decorators mapping code segments to five-pillar definitions (`CONCEPT:OS-5.0`, `CONCEPT:OS-5.1`, `CONCEPT:ECO-4.0`).
- Complete concept mapping inside `tests/test_coverage.py`, `tests/test_init.py`, and `tests/test_startup.py`.
- Exhaustive documentation in `AGENTS.md` and `README.md`.

### Fixed
- Ruff compliance formatting and checks across tests and source files.
- Test coverage gaps and lazy-loader import safeguards.

## [0.2.1] - 2026-04-29

### Added
- Initial release
