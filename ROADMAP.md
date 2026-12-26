# Roadmap

This page lists what comes next, roughly in order. It has no dates. Release numbers come from [release-please](CHANGELOG.md), so milestones are named by goal instead of version.

To suggest or pick up an item, [open an issue](https://github.com/AtaCanYmc/RubberOrca/issues/new/choose) first.

## Now: ready for 1.0

The features for a first stable release exist. What is missing is proof on real hardware and a safe way to stop a running command.

- [ ] **Verify both boards.** Complete the [hardware checklist](docs/hardware-verification.md) on a Super Mini and an N16R8, and record the firmware version, operating system, and results.
- [ ] **Stop a running command.** Commands, macros, and scripts block the main loop, so nothing can interrupt them today. Add a stop command that works over BLE, USB, and the web UI, and releases any held keys.
- [ ] **Report the firmware version.** Add it to `status`, so users and clients can tell which commands a board supports.
- [ ] **Recover from lockups.** Enable the task watchdog without triggering it during a valid `delay` of up to 30 seconds, and report the last reset reason in `status`.

## Next: easier daily use

- [ ] **Upload scripts from a file.** Add `rubberorca script upload <file>`, which splits long scripts into `script append` commands. Today each command is limited to 1024 bytes and has to be split by hand.
- [ ] **Read back stored macros and scripts.** No command returns their contents, which also blocks backups.
- [ ] **Back up and restore a board.** Add `rubberorca export` and `rubberorca import` for macros, scripts, and settings. Leave out the passkey, Wi-Fi password, and OTA token. Depends on reading back macros and scripts.
- [ ] **Send any key.** `press` supports a short fixed list. Accept the keys and combinations that scripts already support, such as `F1` to `F12`, `ESC`, and the up and down arrows.
- [ ] **Script tools for MCP.** Add tools to save, list, and run scripts. For now, MCP clients have to use `send_command`.
- [ ] **Faster BLE transfers.** Use the negotiated MTU instead of fixed 20-byte chunks, and report an overflow instead of silently dropping bytes when the receive buffer is full.
- [ ] **Automated hardware tests.** Run the USB and BLE parts of the checklist from Python against a connected board before a release.

## Later

- [ ] **More keyboard layouts.** Add German, French, and UK tables, selected at build time to save flash on the Super Mini.
- [ ] **More DuckyScript.** Start with `REPEAT`, then consider variables and conditions.
- [ ] **Run a macro from the board.** A short press of `BOOT` runs `m0` without a connected client. Off by default.
- [ ] **Signed firmware updates.** Verify an Ed25519 signature before an OTA update switches partitions. The token alone does not prove who built the image.
- [ ] **Script studio on the website.** Write and check scripts in the browser, then save them to a board over Web Serial or Web Bluetooth.
- [ ] **Printable cases.** Publish STEP and STL files for both boards.

## Shipped

**Unreleased, on `main`**

- [x] `status` command with uptime, memory, script storage, BLE signal, and layout. Not yet checked on a physical board.
- [x] `script list` and `help` output in the Python client.

**Available in v0.1.4**

- [x] USB keyboard, mouse, media keys, and serial from one ESP32-S3, on two boards.
- [x] BLE control compatible with RubberOtter v1 clients, with an optional passkey.
- [x] Command chains and 16 macros stored in NVS.
- [x] US and Turkish Q layouts.
- [x] DuckyScript files stored in LittleFS.
- [x] Python SDK, CLI, and MCP server.
- [x] Browser flasher for both boards.
- [x] Status LED and build-time USB identity options.
- [x] N16R8 Wi-Fi workstation with a web UI, HTTP and WebSocket control, and token-protected OTA updates.

## Not planned

- **Native BLE keyboard mode.** It would require pairing with the target computer. See [ADR-0001](docs/adr/ADR-0001-ble-gatt-over-native-ble-hid.md).
- **Breaking the RubberOtter v1 protocol.** Existing clients must keep working.
