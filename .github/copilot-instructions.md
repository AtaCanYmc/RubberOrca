# Copilot instructions for RubberOrca

## Project scope

RubberOrca is ESP32-S3 Arduino firmware for PlatformIO. It presents a wired USB HID keyboard, mouse, and consumer control device, while receiving framed commands over BLE GATT `0xFFE0`/`0xFFE1` and USB CDC Serial. The repository also includes a Python SDK/CLI/MCP package in `python/` and a static Web Serial flasher in `site/`.

## Build, test, and lint

- `make test` runs both the native C++ suite and all Python tests.
- `pio test -e native` runs the host-side Unity protocol and command tests. It is fast and does not require hardware.
- `pio test -e native -f test_protocol` selects the Unity suite. Unity exposes the suite as one binary, not individual test cases.
- `python3 -m unittest discover -s python/tests -v` runs the complete Python SDK, CLI, and MCP suite.
- Example single Python test:
  `python3 -m unittest discover -s python/tests -p 'test_cli.py' -k test_build_frame_and_xor -v`
- `make build` builds both ESP32-S3 targets. Use `make build-supermini` or `make build-n16r8` for one target.
- `make check` runs tests, both builds, and documentation checks.
- `make lint-docs` validates required files, Markdown prose rules, and internal links.
- `make install-python` installs the Python package in editable mode.
- `make devices`, `make flash-supermini PORT=/dev/...`, `make flash-n16r8 PORT=/dev/...`, and `make monitor` cover hardware operations.
- Hardware verification in `docs/hardware-verification.md` requires a physical board and cannot run in CI.

CI reproduces native tests, Python tests, both board builds, required governance files, and internal documentation links.

## Architecture

- `main.cpp` is the Arduino entry point. BLE writes arrive in `BleTransport.cpp` on the NimBLE task; `loop()` on core 1 drains BLE and USB CDC through `PacketParser` and `CommandExecutor`.
- `include/Backend.h` is the hardware abstraction boundary. `Esp32Backend.cpp` implements USB HID, Consumer Control, mouse, NVS, and output. `test/test_protocol/test_protocol.cpp` supplies the in-memory implementation used by native tests.
- Protocol and command code must remain free of Arduino headers. Any ESP32-only file or block should be guarded with `ARDUINO_ARCH_ESP32`.
- `include/Protocol.h` owns wire constants, BLE UUIDs, ring-buffer size, payload limits, and macro limits. Preserve the RubberOtter v1 frame format, XOR checksum, ACK codes, and raw single-byte fallbacks.
- `PacketParser.cpp` reads STX/ETX frames and raw fallback bytes. It writes incoming BLE bytes into a 2048-byte ring buffer protected in the BLE task. Parsing and command execution run in `loop()`.
- `CommandExecutor.cpp` handles command chains, escaping, NVS macros, scripts, jiggler state, and ACK success or failure. It uses static buffers and caps macro recursion at depth 2.
- `Esp32Backend.cpp` initializes TinyUSB HID and sends status to BLE/Serial. Board selection is compile-time controlled in `platformio.ini`: `RO_BOARD_SUPERMINI`, `RO_BOARD_N16R8`, `RO_ENABLE_LITTLEFS`, and `RO_ENABLE_WIFI_WORKSTATION`.
- The native PlatformIO environment compiles only `Utils.cpp`, `KeyLayout.cpp`, `DuckyRunner.cpp`, `PacketParser.cpp`, and `CommandExecutor.cpp`. Add a new host-testable `.cpp` file to `build_src_filter` in `platformio.ini` or native tests will not compile it.
- NVS state is in the `orca` namespace. `ble_name`, `ble_passkey`, `kbd_layout`, and `m0` through `m15` are documented in `docs/architecture.md`.
- `python/rubberorca/` contains the SDK, CLI entrypoint, and stdio MCP server. Python tests mock transports and do not require a device or BLE adapter.
- `site/` is a static browser Web Serial flasher and simulator deployed by GitHub Pages. Files under `site/firmware/` are generated and ignored.

## Conventions and constraints

- Use Conventional Commits: `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, or `ci`.
- Keep behavior compatible with existing RubberOtter v1 clients.
- When adding or changing a command, update `sendHelp()` in `src/CommandExecutor.cpp`, the command table in `README.md`, `docs/protocol.md`, and `test/test_protocol/test_protocol.cpp`.
- Protocol, command, and bounds changes need matching native Unity coverage.
- Do not block or perform HID actions in BLE callbacks. Copy bytes into the ring buffer and let `loop()` process them.
- Do not hand-bump release versions. release-please manages `version.txt`, `CHANGELOG.md`, Python package metadata, and site manifest versions.
- Markdown is checked for em-dashes and a fixed list of prohibited marketing words. Keep documentation plain and specific.
- Follow the existing formatting: 2-space indentation for C++ and Markdown, 4-space indentation for Python, LF line endings, and a final newline.
