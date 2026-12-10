# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.5.3] - 2026-12-10

### Changed

- Using constant and password check from offspot-config 2.12

## [1.5.2] - 2026-11-26

### Added

- health-check to image

## [1.5.1] - 2026-11-18

### Fixed

- Admin password in read-only compose (offspot-config)

## [1.5.0] – 2026-11-17

### Added

- Link to content-filter
- Restart device option
- Ability to change Admin Password
- Ability to change boot-order

### Changed

- Optional/Kiosk now visibly marked as coming soon

## [1.4.2] - 2026-03-13

### Fixed

- Added custom timeouts to bridge request to prevent timeout on Pi3B (#9)

## [1.4.1] - 2026-03-13

### Fixed

- Link to Clock settings (#5)

## [1.4.0] - 2026-03-12

### Added

- Password visibility toggle on login page (dashboard#46)

## Fixed

- Unable to login in on out-of-time systems (#8)

## [1.3.2] - 2025-12-11

### Fixed

- Using relative URLs only for resources and links (#4)

## [1.3.1] - 2025-12-04

### Fixed

- Classmethod typing not py3.12 compatible

## [1.3] - 2025-12-03

### Changed

- Using alpine python (3.12) instead of 3.14 from uv (#3)

## [1.2] - 2025-12-01

### Fixed

- WiFi profile not representative on Pi3B (#1)

### Changed

- Defaulting to INFO log level unless `DEBUG` ENV is present (#2)
- Using offspot-config 2.9.0

## [1.1] - 2025-12-01

### Changed

- Using offspot-config release

## [1.0] - 2025-11-29

### Added

- WiFi config change (Profile, SSID – if capability enabled, Passphrase)
- SSH service
- Links to known admin services
