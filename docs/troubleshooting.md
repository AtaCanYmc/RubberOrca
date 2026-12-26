[Back to Documentation](README.md)

# Troubleshooting

## Flashing

**The web flasher says the browser is not supported.** Web Serial needs desktop Chrome, Edge, or Opera. Safari and Firefox users can run `make flash-supermini` or `make flash-n16r8`.

**No serial port appears.** Try another cable, since many USB-C cables only charge. Then hold `BOOT`, tap `RST`, release `BOOT`, and try again.

**The port appears but flashing fails.** Close any serial monitor that is using the port. If the wrong port was chosen, pass one explicitly: `make flash-n16r8 PORT=/dev/cu.usbmodem1101`.

## USB

**The board does not type on an N16R8.** Move the cable to the port marked `USB`. The `UART` port cannot send keyboard or mouse input.

**The wrong characters appear.** The board and target computer must use the same layout. Run `rubberorca layout us` or `rubberorca layout tr_q`, and select the matching layout in the operating system.

**The first characters are missing.** The target window was not ready. Add a pause before typing, for example `press gui 50 && delay 500 && type "terminal"`.

## Bluetooth LE

**`rubberorca scan` finds nothing.** Check that Bluetooth is on and that your terminal has Bluetooth permission. On macOS, look in System Settings, Privacy & Security, Bluetooth. Disconnect other clients, then allow more time with `rubberorca --timeout 10 scan`.

**The connection fails after changing the passkey.** Reset the board, remove RubberOrca from the operating system's Bluetooth devices, and pair again.

**You forgot the passkey.** Connect over USB and turn it off, then reset the board: `rubberorca --port /dev/cu.usbmodem1101 ble-passkey off`.

## Error codes

The CLI prints `ERR(code=N)` and exits with status `2` when the board rejects a command.

| Code | Meaning | What to check |
| :--- | :--- | :--- |
| `1` | A command failed or is not valid | Spelling, argument range, and whether the board supports it. `wifi` and `ota token` need an N16R8. |
| `2` | The payload is over 1024 bytes | Split it into several commands or `script append` calls. |
| `3` | The checksum does not match | Your frame encoder. Compare it with the [protocol reference](protocol.md#framed-packet-format). |

**The command ran, but the CLI reported a timeout.** The board replies after the whole chain finishes. Set `--timeout` higher than the total delay in the command.

**A macro or script will not stop.** Run `rubberorca stop`. If another BLE client is connected, send it from that client or over USB with `--port`. Firmware 0.1.4 and earlier does not support `stop`, so press `RST` instead.

## Reset everything

This erases the firmware, macros, scripts, and settings. Flash the board again afterward.

```bash
make erase-supermini   # or: make erase-n16r8
```

Still stuck? [Open an issue](https://github.com/AtaCanYmc/RubberOrca/issues/new/choose) with the board, firmware version, command, and output.
