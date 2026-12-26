[Back to Documentation](README.md)

# CLI and MCP Reference

The `python/` package ships a Python SDK (`RubberOrca`) and two console entry points sharing `rubberorca.protocol` and `rubberorca.transport`: `rubberorca` for terminal automation and `rubberorca-mcp` for AI agent tool execution over stdio JSON-RPC 2.0.

![RubberOrca CLI and MCP Architecture](diagrams/cli-mcp-flow.svg)

## Installation

```bash
pip install rubberorca
# Or editable from source:
pip install -e ./python
```

Requires Python 3.9 or newer. Runtime dependencies are `bleak` and `pyserial`.

## Python SDK (`RubberOrca`)

```python
from rubberorca import RubberOrca

# Auto-discover over BLE 0xFFE0 (or pass port="/dev/cu.usbmodem1101" / address="...")
orca = RubberOrca(timeout=3.0)
orca.type("hello from RubberOrca")
orca.key("enter")
orca.set_layout("tr_q")
orca.set_ble_passkey(482913)
orca.jiggler("toggle")
```

| Method | Arguments | Behavior |
| :--- | :--- | :--- |
| `RubberOrca.scan(timeout=4.0)` | Optional timeout | Returns `{"ble": [...], "serial": [...]}` device lists. |
| `send(command)` | Raw string | Sends any command or `&&` / `;` chain and returns `Ack`. |
| `raw_byte(value)` | `0x10`..`0x8F` | Sends single-byte fallback without ACK. |
| `type(text)` | String | Escapes quotes/newlines/tabs and sends `type "..."`. |
| `status()` | None | Returns an `Ack` with device health in `text`. See [the keys](protocol.md#text-responses). |
| `stop()` | None | Stops the running command, macro, or script and releases held keys. |
| `delay(ms)` | `1`..`30000` | Pauses execution on device. |
| `key(name)` | `enter\|tab\|backspace` | Sends single keystroke. |
| `press(mod, ms=None)` | Modifier/combo, optional ms | Sends modifier or shortcut combo (`1`..`5000` ms). |
| `media(action)` | Media key name | Sends Consumer Control media key. |
| `mouse_move(dx, dy)` | Signed ints | Relative pointer movement (clamped to `[-127, 127]`). |
| `mouse_click(button="left")` | `left\|right\|middle` | Clicks mouse button. |
| `mouse_scroll(amount)` | Signed int | Scrolls vertical wheel (clamped to `[-127, 127]`). |
| `jiggler(state="toggle")` | `on\|off\|toggle` | Controls mouse jiggler. |
| `macro_define(slot, body)` | `m0`..`m15`, string | Saves macro in ESP32 NVS. |
| `macro_run(slot)` | `m0`..`m15` | Executes stored NVS macro. |
| `set_ble_name(name)` | 1..29 printable ASCII | Persists BLE advertising name in NVS. |
| `set_ble_passkey(passkey)` | `100000`..`999999` or `"off"` | Configures BLE bonding passkey in NVS. |
| `set_layout(layout)` | `"us"` or `"tr_q"` | Persists active keyboard layout in NVS. |
| `script_save(name, body, append=False)` | Strings, optional bool | Creates, replaces, or extends a LittleFS script. |
| `script_run(name)` | String | Runs a stored script. |
| `script_delete(name)` | String | Deletes a stored script. |
| `script_list()` | None | Returns an `Ack` with the list in `text`. Needs a version after 0.1.4. |
| `wifi_on()`, `wifi_off()` | None | Starts or stops the SoftAP. N16R8 only. |
| `wifi_ap(ssid, password)` | Strings | Saves WPA2 credentials and starts the SoftAP. N16R8 only. |
| `set_ota_token(token)` | 12..64 chars or `"off"` | Sets or clears the web API and OTA token. N16R8 only. |

## CLI (`rubberorca`)

### Global Flags

| Flag | Default | Description |
| :--- | :--- | :--- |
| `--port <PORT>` | None | Use USB CDC Serial instead of BLE GATT. |
| `--address <ADDR>` | None | Pin a specific BLE MAC address or macOS CoreBluetooth UUID. |
| `--baud <RATE>` | `115200` | Serial baud rate when `--port` is set. |
| `--timeout <SEC>` | `3.0` | Discovery, connect, and ACK timeout in seconds. |
| `--seq <0..255>` | `1` | Packet sequence number echoed in the 6-byte ACK. `stop` always uses `0`. |

### Subcommands

| Subcommand | Arguments | Wire Output |
| :--- | :--- | :--- |
| `scan` | None | Lists BLE `0xFFE0` peripherals and local serial ports. |
| `status` | None | Prints uptime, free memory, script storage, BLE signal, and layout. |
| `stop` | None | Stops the running command, macro, or script and releases held keys. |
| `send` | `<payload>` | Sends raw command or `&&` / `;` chain verbatim. |
| `type` | `<text>` | Escapes `"`, `\`, `\n`, `\t` and sends `type "..."`. |
| `key` | `enter\|tab\|backspace` | Sends single keystroke command. |
| `press` | `<mod> [ms]` | Sends `press <mod>` or `press <mod> <ms>` (`1`..`5000` ms). |
| `media` | `play_pause\|volume_up\|volume_down\|next\|prev\|mute` | Sends Consumer Control media command. |
| `mouse move` | `<dx> <dy>` | Sends `mouse move <dx> <dy>` (clamped to `[-127, 127]`). |
| `mouse click` | `[left\|right\|middle]` | Sends `mouse click <button>` (defaults to `left`). |
| `mouse scroll` | `<amount>` | Sends `mouse scroll <amount>` (clamped to `[-127, 127]`). |
| `jiggler` | `on\|off\|toggle` | Controls the 5-second return-to-origin mouse jiggler. |
| `macro define` | `<m0..m15> <body>` | Saves command chain into ESP32 NVS slot. |
| `macro run` | `<m0..m15>` | Executes stored NVS macro slot. |
| `ble-name` | `<name>` | Persists printable ASCII BLE name (`1`..`29` chars) in NVS. |
| `ble-passkey` | `<6-digit\|off>` | Persists 6-digit BLE bonding passkey (`100000`..`999999`) or disables bonding (`off`). |
| `layout` | `us\|tr_q` | Switches active USB HID keyboard layout and persists in NVS. |
| `script save` | `<name> <body>` | Creates or replaces a LittleFS script. |
| `script append` | `<name> <body>` | Adds a line to a LittleFS script. |
| `script run`, `script del` | `<name>` | Runs or deletes a stored script. |
| `script list` | None | Prints stored scripts and their sizes. Needs a version after 0.1.4. |
| `wifi on`, `wifi off` | None | Starts or stops the SoftAP. N16R8 only. |
| `wifi ap` | `<ssid> <password>` | Saves WPA2 credentials and starts the SoftAP. N16R8 only. |
| `ota-token` | `<token\|off>` | Sets or clears the web API and OTA token. N16R8 only. |
| `raw-byte` | `<hex_or_dec>` | Sends single-byte fallback (`0x10`..`0x8F`) without ACK. |

### Exit Codes

| Code | Meaning |
| :--- | :--- |
| `0` | Command succeeded (`ACK ok=1`) or `scan` / `raw-byte` completed. |
| `1` | Transport, timeout, framing, or argument error. |
| `2` | Device returned NACK (`ACK ok=0`, error code printed). |

## MCP Server (`rubberorca-mcp`)

`rubberorca-mcp` implements Model Context Protocol `2024-11-05` over stdin/stdout using Python's standard library (`json`, `asyncio`).

### Supported JSON-RPC Methods

- `initialize`
- `notifications/initialized`
- `ping`
- `tools/list`
- `tools/call`

### Exposed MCP Tools

These tools send real input to the target computer. Keep approval prompts on in your MCP client, especially for `type_text`, `macro_run`, and `send_command`.

| Tool | Required Arguments | Optional Arguments |
| :--- | :--- | :--- |
| `scan_devices` | None | `timeout` (`0.5`..`15.0`) |
| `device_status` | None | `port`, `address` |
| `stop` | None | `port`, `address` |
| `type_text` | `text` | `port`, `address` |
| `press_key` | `key` | `ms` (`1`..`5000`), `port`, `address` |
| `media_control` | `action` | `port`, `address` |
| `mouse_action` | `action` (`move`, `click`, `scroll`) | `dx`, `dy`, `button`, `amount`, `port`, `address` |
| `jiggler` | `state` (`on`, `off`, `toggle`) | `port`, `address` |
| `macro_define` | `slot` (`m0`..`m15`), `body` | `port`, `address` |
| `macro_run` | `slot` (`m0`..`m15`) | `port`, `address` |
| `send_command` | `command` | `port`, `address` |

### Environment Variables

| Variable | Default | Purpose |
| :--- | :--- | :--- |
| `RUBBERORCA_PORT` | Unset | Default USB CDC serial port when tool calls omit `port`. |
| `RUBBERORCA_ADDRESS` | Unset | Default BLE address/UUID when tool calls omit `address`. |
| `RUBBERORCA_TIMEOUT` | `3.0` | Default transport timeout in seconds. |

### MCP Client Configuration

BLE auto-discovery (default):

```json
{
  "mcpServers": {
    "rubberorca": {
      "command": "rubberorca-mcp",
      "args": []
    }
  }
}
```

Pinned USB CDC Serial device:

```json
{
  "mcpServers": {
    "rubberorca": {
      "command": "rubberorca-mcp",
      "args": ["--port", "/dev/cu.usbmodem1101"]
    }
  }
}
```

## Publishing to PyPI

Releases are automated via `.github/workflows/release-please.yml` using PyPI Trusted Publishing (`environment: pypi`, `id-token: write`). When Release Please cuts a GitHub Release, CI syncs `python/pyproject.toml` and `python/rubberorca/__init__.py`, runs `python/tests`, builds `python/dist/`, and publishes `rubberorca` to PyPI.

## Verification

```bash
make test-python
```
