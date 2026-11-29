# AGENTS.md

RubberOrca is ESP32-S3 firmware (Arduino via PlatformIO) that presents a wired USB HID keyboard/mouse/consumer device while accepting commands over BLE GATT `0xFFE0`/`0xFFE1` and USB CDC Serial. The repo also contains a Python SDK/CLI/MCP package (`python/`) and a static flasher site (`site/`).

## Commands

- `make test` runs both suites: `pio test -e native` and `python3 -m unittest discover -s python/tests -v`.
- `pio test -e native` is fast (under a second). One Unity binary covers all cases; `-f test_protocol` selects the suite, not a single test case.
- One Python test: `python3 -m unittest discover -s python/tests -p 'test_cli.py' -k test_build_frame_and_xor -v`.
- `make build` builds both boards. Use `make build-supermini` or `make build-n16r8` for one.
- `make check` = test + build + `lint-docs`. CI runs native tests, Python tests, both board builds, and an internal-link check.
- `make lint-docs` also rejects em-dashes and buzzwords in every `.md` file. Keep prose free of em-dashes.
- `make install-python` installs the package editable. `make flash-supermini PORT=/dev/...`, `make monitor`, `make size`, and `make package` cover hardware and release staging.
- Hardware checks in `docs/hardware-verification.md` need a physical board and cannot run in CI.

## Architecture

- `include/Backend.h` is the hardware abstraction. `src/Esp32Backend.cpp` implements it on ESP32; `test/test_protocol/test_protocol.cpp` supplies an in-memory mock for native tests. Protocol and command code must not include Arduino headers or it will stop compiling for `native`.
- `src/main.cpp` owns `setup()`/`loop()`. BLE writes arrive on core 0 (NimBLE task) into a locked ring buffer; parsing and execution happen on core 1 (`loopTask`). Do not block inside BLE callbacks.
- The `native` env in `platformio.ini` compiles only `Utils.cpp`, `KeyLayout.cpp`, `DuckyRunner.cpp`, `PacketParser.cpp`, and `CommandExecutor.cpp`. New host-testable `.cpp` files must be added to `build_src_filter` or native tests will not see them.
- Build flags select hardware: `RO_BOARD_SUPERMINI` / `RO_BOARD_N16R8`, `RO_ENABLE_LITTLEFS` (both boards), and `RO_ENABLE_WIFI_WORKSTATION` (N16R8 only). ESP32-only translation units are wrapped in `#ifdef ARDUINO_ARCH_ESP32`.
- `src/DuckyRunner.*` and `src/ScriptStore.*` implement LittleFS DuckyScript storage. `src/WifiWorkstation.*` and `src/OtterDeckUi.h` implement the N16R8 SoftAP, WebSocket, and OTA UI. Both reach hardware only through `Backend.h`.
- Wire constants, buffer limits, and BLE UUIDs live in `include/Protocol.h`. NVS keys (namespace `orca`) are documented in `docs/architecture.md`.
- Python entrypoints are `rubberorca.cli:main` and `rubberorca.mcp_server:main`. Tests mock the transport, so no device or BLE adapter is needed.
- `site/` deploys to GitHub Pages on `site/**` changes and releases. `site/firmware/` is gitignored and populated by CI.

## Conventions and gotchas

- Use Conventional Commits (`feat`, `fix`, `docs`, `refactor`, `test`, `chore`, `ci`). release-please builds `CHANGELOG.md` and releases from them.
- Do not hand-bump versions. release-please owns `version.txt`, `CHANGELOG.md`, `python/pyproject.toml`, `python/rubberorca/__init__.py`, `site/index.html`, and `site/manifest*.json`.
- When adding or changing a command, update all of: `sendHelp()` in `src/CommandExecutor.cpp`, the command table in `README.md`, `docs/protocol.md`, and `test/test_protocol/test_protocol.cpp`.
- Preserve RubberOtter v1 wire compatibility: `STX`/`ETX` framing, XOR checksum, ACK codes, and single-byte fallbacks.
- `make lint-docs` also rejects a fixed list of marketing buzzwords in Markdown, so keep prose plain and specific.
- `.editorconfig` enforces 2-space indentation (4 for Python), LF line endings, and a final newline.
