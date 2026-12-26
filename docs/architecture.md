[Back to Documentation](README.md)

# Architecture

RubberOrca puts the work of RubberOtter's `ATmega32U4` and `HM-10` on one ESP32-S3. The target computer still sees a wired USB device, and existing clients keep using the same protocol.

## System Data Flow

![RubberOrca System Data Flow](diagrams/architecture-data-flow.svg)

## Concurrency and Thread Safety

- **Core 0 (NimBLE Host Task):** Executes `CharCallbacks::onWrite` and `ServerCallbacks::onConnect` / `onDisconnect` in `src/BleTransport.cpp`. Incoming bytes are copied into a 2048-byte circular buffer protected by a FreeRTOS `portMUX_TYPE` spinlock.
- **Core 1 (Arduino `loopTask`):** Drains `bleTransport_read()` and USB CDC `Serial`, feeds `PacketParser`, runs `CommandExecutor`, and ticks `jiggler_poll()`.
- **Stack Safety:** `CommandExecutor` places the 1025-byte `type` scratch buffer and 1024-byte `macro define` buffer in static storage and caps nested `macro run` recursion at depth 2 to stay inside the `loopTask` stack, which `src/main.cpp` raises from 8 KB to 16 KB.
- **Stopping:** Commands block `loopTask`. While one runs, `command_should_stop()` calls `backend_poll_input()` to move new input into the parser queue, then looks for a `stop` frame there. Nothing else in the queue runs until the current command returns.

## Hardware Abstraction Layer

Protocol parsing (`src/PacketParser.cpp`), command dispatch (`src/CommandExecutor.cpp`), and ACK serialization (`src/Utils.cpp`) depend only on `include/Backend.h` and `include/Protocol.h`.

- On ESP32-S3 (`ARDUINO_ARCH_ESP32`), `src/Esp32Backend.cpp` implements `Backend.h` using Arduino-ESP32 `USBHIDKeyboard`, `USBHIDMouse`, `USBHIDConsumerControl`, `Preferences`, and `BleTransport`.
- On the host (`native` PlatformIO environment), `test/test_protocol/test_protocol.cpp` provides an in-memory spy backend for deterministic Unity testing.

## NVS Storage Layout

Persistent state is stored in ESP32 NVS via `Preferences` under namespace `orca`:

| NVS Key | Type | Max Size | Default | Purpose |
| :--- | :--- | :--- | :--- | :--- |
| `ble_name` | String | 29 bytes | `RubberOrca` | BLE GAP advertising name persisted by `ble name "..."`. |
| `ble_passkey` | UInt32 | 4 bytes | `0` (disabled) | Optional 6-digit static BLE bonding passkey (`100000`..`999999`). |
| `kbd_layout` | UInt8 | 1 byte | `0` (`us`) | Active USB HID keyboard layout (`0` = US, `1` = Turkish Q). |
| `m0` .. `m15` | String | 1023 bytes | Empty | Macro command chains persisted by `macro define mX { ... }`. |
| `wifi_ssid` | String | 32 bytes | `RubberOrca-AP` | SoftAP name persisted by `wifi ap`. N16R8 only. |
| `wifi_pass` | String | 63 bytes | Empty | SoftAP WPA2 password persisted by `wifi ap`. N16R8 only. |
| `ota_token` | String | 64 bytes | Empty (disabled) | API, WebSocket, and OTA token persisted by `ota token`. N16R8 only. |

These values are stored without application-level encryption. Anyone with physical access to the board may be able to read them from flash.

## LittleFS Script Storage

`src/ScriptStore.cpp` stores up to 64 files of 32 KB each under `/scripts/`. `src/DuckyRunner.cpp` executes them one line at a time from a 256-byte buffer, so script size does not affect stack use. See [scripts and macros](scripts-and-macros.md) for the syntax and [ADR-0003](adr/ADR-0003-hybrid-nvs-and-littlefs-storage.md) for the reasoning.

## Wi-Fi Workstation

On the N16R8, `src/WifiWorkstation.cpp` runs an HTTP server on port 80 and a WebSocket server on port 81 from the same `loopTask`. Wi-Fi stays off until `wifi on` or `wifi ap` runs. A long command blocks HTTP requests until it finishes. WebSocket messages are still read, so `stop` works, and other commands wait in an eight-entry queue. See the [Wi-Fi workstation guide](wifi-workstation.md).
