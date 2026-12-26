[Back to Documentation](README.md)

# Wi-Fi workstation

The N16R8 firmware can run its own Wi-Fi access point with a control page called OtterDeck, an HTTP API, a WebSocket, and firmware updates. The Super Mini build does not include it.

Wi-Fi is off after every boot. Turn it on only while you need it.

## Set it up

Choose a token of 12 to 64 printable characters without spaces, and a WPA2 password of 8 to 63 characters. Set the token first:

```bash
rubberorca ota-token "replace-with-your-token"
rubberorca wifi ap "RubberOrca-Lab" "replace-with-your-password"
```

Join the new network, open `http://192.168.4.1`, enter the token, and select **CONNECT**.

The credentials are saved. Later, `rubberorca wifi on` starts the same network and `rubberorca wifi off` stops it.

## HTTP API

Send the token in the `X-Orca-Token` header.

| Request | Body | Success |
| :--- | :--- | :--- |
| `GET /` | None | The OtterDeck page. No token needed. |
| `POST /api/cmd` | A RubberOrca command | `200 OK` |
| `GET /api/scripts` | None | `200` with JSON `[{"name": "...", "size": 0}]` |
| `POST /api/scripts?name=<name>` | Script text | `200 SAVED` |
| `DELETE /api/scripts?name=<name>` | None | `200 DELETED` |
| `POST /api/ota` | Multipart firmware upload | `200 OTA_OK_REBOOTING` |

A wrong token returns `401`. If no token is set, the command and script endpoints return `403` and the OTA endpoint returns `401`.

```bash
curl -H "X-Orca-Token: $ORCA_TOKEN" -H "Content-Type: text/plain" \
  --data 'type "hello" && enter' http://192.168.4.1/api/cmd
```

## WebSocket

Connect to `ws://192.168.4.1:81`. The board sends `AUTH_REQUIRED`. Reply with `auth <token>` and wait for `AUTH_OK`. After that, each text message is run as a command and answered with `OK` or `ERR`. Up to four clients can use it at once.

Send `stop`, or select **STOP** on the page, to end the running command. This also cancels waiting WebSocket commands, which are answered with `ERR`. Up to eight commands can wait while another runs. After that, the board answers `BUSY` and ignores the command.

`stop` over `POST /api/cmd` cannot interrupt anything, because HTTP requests wait for the running command.

## Update the firmware

Build the application image and upload it. Use `firmware.bin`, not the merged `factory` image from the releases page.

```bash
make build-n16r8
curl -H "X-Orca-Token: $ORCA_TOKEN" \
  -F "firmware=@.pio/build/esp32s3_n16r8/firmware.bin" http://192.168.4.1/api/ota
```

The board writes to the inactive partition and restarts when the upload succeeds.

## Security notes

- The access point requires WPA2. Open networks are rejected.
- HTTP and WebSocket traffic is not encrypted beyond WPA2, so do not share the network password.
- Anyone with the token can type on the target computer and replace the firmware.
- `rubberorca ota-token off` disables the API, WebSocket commands, and OTA.

The reasons for this design are in [ADR-0004](adr/ADR-0004-on-demand-wifi-workstation-and-ab-ota.md).
