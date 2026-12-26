<div align="center">

<img src="assets/banner.png" alt="RubberOrca: a keyboard your code can type on" width="100%" />

# RubberOrca

Turn a small ESP32-S3 board into a wired USB keyboard, mouse, and media remote that you control over Bluetooth LE or serial.

[![CI](https://github.com/AtaCanYmc/RubberOrca/actions/workflows/ci.yml/badge.svg)](https://github.com/AtaCanYmc/RubberOrca/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/AtaCanYmc/RubberOrca?include_prereleases&sort=semver)](https://github.com/AtaCanYmc/RubberOrca/releases)
[![PyPI](https://img.shields.io/pypi/v/rubberorca.svg)](https://pypi.org/project/rubberorca/)
[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)

[Flash from your browser](https://atacanymc.com.tr/RubberOrca/#flash) | [Documentation](docs/README.md) | [Control PWA](https://atacanymc.com.tr/RubberDeck/) | [Releases](https://github.com/AtaCanYmc/RubberOrca/releases)

</div>

The target computer sees an ordinary wired USB device, so it needs no driver, Bluetooth pairing, or installed agent. Your phone, script, or AI client sends commands to the board, and the board types them.

- **USB HID and serial on one cable.** Keyboard, mouse, consumer control, and USB CDC share the native USB port.
- **Several ways to drive it.** Use the CLI, Python SDK, MCP server, a browser, or any [RubberOtter](https://github.com/AtaCanYmc/RubberOtter) v1 client.
- **Automation stored on the board.** Keep 16 macros in NVS and longer DuckyScript files in LittleFS.
- **US and Turkish Q layouts.** UTF-8 text is mapped to the right key presses.
- **Optional Wi-Fi workstation.** The N16R8 board can serve a control UI and accept authenticated OTA updates.

## Quick start

You need an [ESP32-S3 Super Mini or N16R8 DevKitC](docs/hardware.md) and a USB-C data cable.

**1. Flash the firmware.** Open the [web flasher](https://atacanymc.com.tr/RubberOrca/#flash) in desktop Chrome, Edge, or Opera and follow the steps. On the N16R8, use the port marked `USB`, not `UART`.

**2. Install the command-line tool.**

```bash
pip install rubberorca
# or: brew install AtaCanYmc/tap/rubberorca
```

**3. Find the board and type something.** Focus a text editor on the target computer first.

```bash
rubberorca scan
rubberorca type "hello from RubberOrca"
```

A successful command prints `ACK seq=1 OK`. If it does not, see [troubleshooting](docs/troubleshooting.md).

## Control it your way

**Python**

```python
from rubberorca import RubberOrca

orca = RubberOrca()  # finds the board over BLE; pass port="/dev/..." for serial
orca.type("git status")
orca.key("enter")
```

**MCP client**

```json
{
  "mcpServers": {
    "rubberorca": {
      "command": "uvx",
      "args": ["--from", "rubberorca", "rubberorca-mcp"]
    }
  }
}
```

An MCP client connected this way can type on the target computer. Review its tool calls before approving them.

**Browser or phone:** open the [RubberDeck Control PWA](https://atacanymc.com.tr/RubberDeck/) ([source](https://github.com/AtaCanYmc/RubberDeck)).

See the [CLI, SDK, and MCP reference](docs/cli-and-mcp.md) and [examples](docs/examples.md) for more.

## How it works

![Commands enter over BLE or USB CDC, pass through the parser and executor, and leave as USB HID reports](docs/diagrams/overview-architecture.svg)

BLE writes and serial bytes feed the same packet parser. The command executor runs each command and sends key, pointer, or media reports through TinyUSB. RubberOrca replaces the separate `ATmega32U4` and `HM-10` chips used by RubberOtter with one ESP32-S3, while keeping its wire protocol. Read [architecture](docs/architecture.md) for the threading and storage model.

## Commands

Send these through `rubberorca send`, the SDK's `send()`, or a [framed packet](docs/protocol.md).

| Command | Arguments | Behavior |
| :--- | :--- | :--- |
| `type` | `"text"` | Types text. Supports `\n`, `\t`, `\"`, and `\\` escapes. |
| `enter`, `tab`, `backspace` | None | Sends one key press. |
| `press` | `<key> [ms]` | Presses `shift`, `ctrl`, `alt`, `gui`, `win`, `right`, `left`, `f5`, `gui l`, `gui d`, or `ctrl shift esc`. |
| `hold`, `release` | `<mod>` | Holds or releases `shift`, `ctrl`, `alt`, `gui`, or `win`. |
| `delay` | `<ms>` | Waits for 1 to 30000 ms. |
| `media` | `<action>` | Sends `play_pause`, `volume_up`, `volume_down`, `next`, `prev`, or `mute`. |
| `mouse move` | `<dx> <dy>` | Moves the pointer by -127 to 127 on each axis. |
| `mouse click` | `left\|right\|middle` | Clicks a mouse button. |
| `mouse scroll` | `<amount>` | Scrolls the wheel by -127 to 127. |
| `jiggler` | `on\|off\|toggle` | Moves the pointer in a 20 px square every 5 seconds. |
| `macro define` | `m0..m15 { body }` | Saves a command chain in NVS. |
| `macro run` | `m0..m15` | Runs a saved macro. Macros can nest two levels deep. |
| `script save`, `script append` | `<name> { body }` | Creates or extends a script in LittleFS. |
| `script run`, `script del` | `<name>` | Runs or deletes a stored script. |
| `script list` | None | Lists stored scripts and their sizes. |
| `layout` | `us\|tr_q` | Sets and saves the keyboard layout. |
| `ble name` | `"name"` | Sets and saves the BLE advertising name. |
| `ble passkey` | `<6-digit\|off>` | Sets or clears the BLE pairing passkey. Applies after a reset. |
| `wifi on`, `wifi off` | None | Starts or stops the Wi-Fi access point. N16R8 only. |
| `wifi ap` | `"ssid" "password"` | Saves WPA2 credentials and starts the access point. N16R8 only. |
| `ota token` | `"token"\|off` | Sets or clears the web API and OTA token. N16R8 only. |
| `vibrate` | `<ms>` | Pulses `VIB_PIN` when it is defined at build time. |
| `stop` | None | Stops the running command, macro, or script and releases held keys. |
| `status`, `info` | None | Reports uptime, free memory, script storage, BLE signal, and layout. |
| `help`, `?` | None | Prints the command list. |

Join commands with `&&` or `;`. Both separators run every command in order, even when an earlier one fails. The board reports an error if any command failed.

## Supported hardware

| Board | Flash / PSRAM | PlatformIO environment | Macros and scripts | Wi-Fi workstation |
| :--- | :--- | :--- | :--- | :--- |
| ESP32-S3 Super Mini | 4 MB / 2 MB | `esp32s3_supermini` | Yes | No |
| ESP32-S3 N16R8 DevKitC | 16 MB / 8 MB | `esp32s3_n16r8` | Yes | Yes |

Physical verification on both boards is still an open item in the [roadmap](ROADMAP.md). Use the [verification checklist](docs/hardware-verification.md) to test yours.

## Security and responsible use

Use RubberOrca only on computers you own or have permission to control.

BLE access is open by default for compatibility with RubberOtter clients, so anyone in radio range can send keystrokes. Set a passkey before using the board outside a trusted space, then reset it:

```bash
rubberorca ble-passkey 482913
```

Choose your own six digits instead of the example. Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md).

## Build from source

Install [PlatformIO Core](https://platformio.org/install/cli) and Python 3.9 or newer.

```bash
git clone https://github.com/AtaCanYmc/RubberOrca.git
cd RubberOrca
make test
make flash-supermini   # or: make flash-n16r8
```

| Path | Contents |
| :--- | :--- |
| [`src/`](src), [`include/`](include) | Firmware, protocol constants, and the hardware abstraction |
| [`python/`](python) | SDK, CLI, MCP server, and their tests |
| [`test/`](test) | Native protocol and command tests |
| [`docs/`](docs) | Guides, references, and architecture decisions |
| [`site/`](site) | Web flasher published to GitHub Pages |

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. Planned work is listed in [ROADMAP.md](ROADMAP.md), and past changes are in [CHANGELOG.md](CHANGELOG.md).

## License

[Apache License 2.0](LICENSE)
