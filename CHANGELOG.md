# Changelog

## [0.1.5](https://github.com/AtaCanYmc/RubberOrca/compare/rubber-orca-v0.1.4...rubber-orca-v0.1.5) (2026-12-26)


### Features

* add link to RubberDeck Control PWA in navigation and update README for client clarification ([cc7e4d7](https://github.com/AtaCanYmc/RubberOrca/commit/cc7e4d7abd7ee03d16130492dfb2dc7cb7f79d7f))
* add status command for device health ([#15](https://github.com/AtaCanYmc/RubberOrca/issues/15)) ([36ce9dc](https://github.com/AtaCanYmc/RubberOrca/commit/36ce9dc5834275e08ff0514162b4e1a9f890ad05))
* add stop command to interrupt running commands ([#17](https://github.com/AtaCanYmc/RubberOrca/issues/17)) ([26110e4](https://github.com/AtaCanYmc/RubberOrca/commit/26110e4f96cf2809b603757164601d7268f20d77))
* **site:** redesign the web flasher with a live frame builder ([bb9e181](https://github.com/AtaCanYmc/RubberOrca/commit/bb9e181146b28511d8047757982e1a3294c67a53))


### Bug Fixes

* **python:** read device text sent before the ACK ([#11](https://github.com/AtaCanYmc/RubberOrca/issues/11)) ([1892e06](https://github.com/AtaCanYmc/RubberOrca/commit/1892e06f85cff9b6b5f62b90b0ac814c9b1e655c))


### Documentation

* **adr:** correct OTA status code in ADR-0004 ([#14](https://github.com/AtaCanYmc/RubberOrca/issues/14)) ([f5a14cc](https://github.com/AtaCanYmc/RubberOrca/commit/f5a14ccdc77b8dd1157e5230d8c8e81c389af946))
* describe script list output ([6aed13b](https://github.com/AtaCanYmc/RubberOrca/commit/6aed13b2a9b90c54c36f786b0c069e2ca4b20d53))
* rewrite README and add user guides ([8753a98](https://github.com/AtaCanYmc/RubberOrca/commit/8753a983659697ad172eca4b3e63c520c7ccf591))
* rewrite README and guides, redesign the flasher site ([ce5708f](https://github.com/AtaCanYmc/RubberOrca/commit/ce5708f2ce2fbea7f03f010f49c1b6c537fac611))
* **roadmap:** reorganize by goal and add missing items ([#16](https://github.com/AtaCanYmc/RubberOrca/issues/16)) ([0be2ba6](https://github.com/AtaCanYmc/RubberOrca/commit/0be2ba6fae190712add232406942579d871643fa))
* **site:** use the atacanymc.com.tr domain in site URLs ([#13](https://github.com/AtaCanYmc/RubberOrca/issues/13)) ([7a3eaf5](https://github.com/AtaCanYmc/RubberOrca/commit/7a3eaf5b563391fc5e8b3f6886ed33dabe952e00))

## [0.1.4](https://github.com/AtaCanYmc/RubberOrca/compare/rubber-orca-v0.1.3...rubber-orca-v0.1.4) (2026-11-21)


### Features

* add hardware verification checklist for ESP32-S3 Super Mini and N16R8 DevKitC ([52e5c90](https://github.com/AtaCanYmc/RubberOrca/commit/52e5c90734e443ae48891d3ddcb6746fb42cd242))
* add PyPI and Homebrew badges to README for improved visibility ([29aaa78](https://github.com/AtaCanYmc/RubberOrca/commit/29aaa7815119f4e11336bb84d76489fca2173dd5))
* implement LittleFS script storage and on-demand Wi-Fi Workstation with authenticated OTA ([34d2152](https://github.com/AtaCanYmc/RubberOrca/commit/34d2152e4e34e4d31f6b68de8e25903319ff1906))
* update installation instructions for Homebrew and PyPI in documentation ([35a9556](https://github.com/AtaCanYmc/RubberOrca/commit/35a9556089f464dad026f12c97a2eefef23842a1))

## [0.1.3](https://github.com/AtaCanYmc/RubberOrca/compare/rubber-orca-v0.1.2...rubber-orca-v0.1.3) (2026-11-21)


### Features

* add CLI, MCP, and Python SDK usage examples and documentation ([7333f03](https://github.com/AtaCanYmc/RubberOrca/commit/7333f03741120fa7c97139ba369a09e8161b8fcf))
* add web-based firmware flasher and simulator for RubberOrca ([90cc021](https://github.com/AtaCanYmc/RubberOrca/commit/90cc021b70dbdbad59007065f413cfec09125718))
* enhance accessibility and interactivity in UI components ([b348898](https://github.com/AtaCanYmc/RubberOrca/commit/b3488983e968de831678589ec30b52772286bf27))
* restructure GitHub Actions workflow for deployment and Homebrew tap updates ([78a088e](https://github.com/AtaCanYmc/RubberOrca/commit/78a088e275df5b96bb025163fe62335a2faa27d0))
* restructure Python package and update CLI commands for RubberOrca ([c86c344](https://github.com/AtaCanYmc/RubberOrca/commit/c86c344033eb2bccb4714e7fafe0ded7d52c977b))
* update documentation for RubberOrca SDK and PyPI publishing process ([149d9b9](https://github.com/AtaCanYmc/RubberOrca/commit/149d9b981ce4ee5fbf14e23dbdfb7ac72eb38a6d))
* update release-please configuration and add version tracking for site files ([31f3f12](https://github.com/AtaCanYmc/RubberOrca/commit/31f3f12f09e600612fe2ce024d2ecb852c7ba354))

## [0.1.2](https://github.com/AtaCanYmc/RubberOrca/compare/rubber-orca-v0.1.1...rubber-orca-v0.1.2) (2026-11-21)


### Features

* add BLE passkey bonding and USB keyboard layout support ([a011647](https://github.com/AtaCanYmc/RubberOrca/commit/a0116476f5999ca489f8a1b9eb7bb2702e2a6750))
* add CLI and MCP reference documentation for rubberorca ([311e242](https://github.com/AtaCanYmc/RubberOrca/commit/311e242d085e075f073af00cc81a8f200690dde1))
* add MCP server for RubberOrca with JSON-RPC 2.0 support ([6d4c3d3](https://github.com/AtaCanYmc/RubberOrca/commit/6d4c3d3c6832012e356f39b5071d3f3036ab765a))
* implement CLI for RubberOrca with command parsing and BLE/USB support ([99419b6](https://github.com/AtaCanYmc/RubberOrca/commit/99419b636063bfd9f0dd10951bf7a15bb7f3a5ec))

## [0.1.1](https://github.com/AtaCanYmc/RubberOrca/compare/rubber-orca-v0.1.0...rubber-orca-v0.1.1) (2026-11-21)


### Bug Fixes

* **security:** bound command durations, stack depth, input sanitization, and workflow permissions ([a7a8e8a](https://github.com/AtaCanYmc/RubberOrca/commit/a7a8e8a74d8e6cabb1e57d6182f24729b4713a20))


### Documentation

* add architecture, hardware, and protocol documentation ([5bb5bc9](https://github.com/AtaCanYmc/RubberOrca/commit/5bb5bc9828c2643f30a07aaa4e36ba1afd3ffa99))
* add examples for controlling RubberOrca over BLE, USB, and Web Bluetooth ([9b2191f](https://github.com/AtaCanYmc/RubberOrca/commit/9b2191fc3c6290a5ee3a197995c8810d9bfe30e4))
* update README to include project logo and directory structure ([04275a0](https://github.com/AtaCanYmc/RubberOrca/commit/04275a0e05f4c975bb21704327d5c380bbaca858))
* update README to include release, MCU, PlatformIO, and transport badges ([795c1d1](https://github.com/AtaCanYmc/RubberOrca/commit/795c1d15465f12891746222710124626b338a9cf))
