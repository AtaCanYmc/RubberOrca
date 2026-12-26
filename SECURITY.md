# Security Policy

## Supported Versions

| Version | Supported |
| :--- | :--- |
| `main` (v1.x) | Yes |

## Security Scope

RubberOrca emulates a wired USB HID keyboard and mouse controlled over BLE 5.0. Security reports of particular interest include:

- BLE passkey or bonding bypasses when `ble passkey` is set.
- Buffer overflows, integer overflows, or parser crashes in `PacketParser` and `CommandExecutor`.
- Authentication bypasses in the N16R8 HTTP API, WebSocket, or OTA endpoint.
- NVS corruption or unintended USB HID injection outside authorized commands.

BLE access without a passkey is the documented default and is not a vulnerability. Set one with `rubberorca ble-passkey <6-digit>` and reset the board before using it outside a trusted space.

## Reporting a Vulnerability

Do not open public GitHub issues for security vulnerabilities.

Report issues privately through one of these channels:

1. **GitHub Security Advisories:** [Report a vulnerability](https://github.com/AtaCanYmc/RubberOrca/security/advisories/new)
2. **Email:** `atacanymc@gmail.com`

Include the affected board target, firmware commit hash, reproduction steps, and any captured BLE or serial frames.

## Response SLA

- Initial acknowledgement within 48 hours.
- Triage and remediation timeline provided within 5 business days.
- Coordinated public disclosure after a patched release is available.
