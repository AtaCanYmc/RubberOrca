[Back to Documentation](README.md)

# Getting started

This guide takes you from a blank board to a typed line of text.

## What you need

- An ESP32-S3 Super Mini or ESP32-S3 N16R8 DevKitC. See [hardware](hardware.md) for the differences.
- A USB-C cable that carries data.
- Desktop Chrome, Edge, or Opera for the web flasher.
- Python 3.9 or newer for the command-line tool.

## 1. Flash the board

1. Connect the board. On the N16R8, use the port marked `USB`.
2. Hold `BOOT`, tap `RST`, then release `BOOT` to enter download mode.
3. Open the [web flasher](https://atacanymc.github.io/RubberOrca/#flash), choose your board, and select **Connect and flash**.
4. Choose the serial port that appears. Accept the erase prompt for a first install. Erasing removes any saved macros, scripts, and settings.
5. Press `RST` when the flasher finishes.

To build and flash from source instead, run `make flash-supermini` or `make flash-n16r8`.

## 2. Connect it to the target computer

Plug the board into the computer that should receive the keystrokes. It appears as `RubberOrca HID`, a wired USB keyboard and mouse. macOS may open Keyboard Setup Assistant; you can close it.

Boards with a supported RGB LED show dim blue while they wait for a BLE client.

## 3. Install the client

Install the client on the computer you will send commands from. It can be the same computer.

```bash
pip install rubberorca
```

On macOS or Linux you can use Homebrew instead:

```bash
brew install AtaCanYmc/tap/rubberorca
```

## 4. Send the first command

```bash
rubberorca scan
```

The board should be listed under BLE devices. Focus an empty text editor on the target computer, then run:

```bash
rubberorca type "hello from RubberOrca"
```

You should see the text in the editor and `ACK seq=1 OK` in the terminal. To use USB serial instead of BLE, add the port from `scan` before the subcommand:

```bash
rubberorca --port /dev/cu.usbmodem1101 type "hello over serial"
```

## 5. Set a BLE passkey

The BLE service is open until you set a passkey, so anyone in range can type through the board. Pick six digits from `100000` to `999999`:

```bash
rubberorca ble-passkey 482913
```

Reset the board to apply it. Your operating system asks for the passkey on the next connection.

## Next steps

- Save repeated actions with [macros and scripts](scripts-and-macros.md).
- Drive the board from [Python or an MCP client](cli-and-mcp.md).
- If a step failed, check [troubleshooting](troubleshooting.md).
