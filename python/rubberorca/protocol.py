from __future__ import annotations

from dataclasses import dataclass, replace
from typing import Optional

STX = 0x02
ETX = 0x03
VERSION = 0x01
PAYLOAD_MAX = 1024
ACK_LEN = 6
BLE_CHUNK_SIZE = 20

# Reserved so the ACK of `stop` differs from the ACK of the command it interrupts
STOP_SEQ = 0

SERVICE_UUID = "0000ffe0-0000-1000-8000-00805f9b34fb"
CHAR_UUID = "0000ffe1-0000-1000-8000-00805f9b34fb"


class ProtocolError(ValueError):
    """Raised when frame encoding or ACK decoding fails."""


@dataclass(frozen=True)
class Ack:
    seq: int
    ok: bool
    code: int
    text: str = ""


def escape_text(text: str) -> str:
    """Escape text for the RubberOrca `type "..."` command."""
    return (
        text.replace("\\", "\\\\")
        .replace('"', '\\"')
        .replace("\n", "\\n")
        .replace("\t", "\\t")
    )


def build_frame(payload: str, seq: int = 1) -> bytes:
    """Encode a command string into an STX/ETX XOR-checked binary frame."""
    data = payload.encode("utf-8")
    if len(data) > PAYLOAD_MAX:
        raise ProtocolError(f"Payload length {len(data)} exceeds PAYLOAD_MAX ({PAYLOAD_MAX})")
    xor = 0
    for b in data:
        xor ^= b
    header = bytes([STX, VERSION, seq & 0xFF, (len(data) >> 8) & 0xFF, len(data) & 0xFF])
    return header + data + bytes([xor, ETX])


def parse_ack(raw: bytes | bytearray) -> Ack:
    """Parse a 6-byte ACK frame `[STX, VER, SEQ, OK, CODE, ETX]`."""
    if len(raw) != ACK_LEN:
        raise ProtocolError(f"Expected {ACK_LEN} ACK bytes, got {len(raw)}")
    if raw[0] != STX or raw[5] != ETX:
        raise ProtocolError(f"Invalid ACK framing: {bytes(raw).hex()}")
    if raw[1] != VERSION:
        raise ProtocolError(f"Unsupported ACK version: {raw[1]}")
    return Ack(seq=raw[2], ok=bool(raw[3]), code=raw[4])


def _find_ack(raw: bytes | bytearray, seq: Optional[int]) -> Optional[tuple[int, int]]:
    """Return `(text_start, ack_start)` of the first whole ACK for `seq`, skipping others."""
    text_start = 0
    while True:
        start = raw.find(STX, text_start)
        if start < 0 or len(raw) < start + ACK_LEN:
            return None
        if seq is None or raw[start + 2] == seq:
            return text_start, start
        text_start = start + ACK_LEN


def ack_received(raw: bytes | bytearray, seq: Optional[int] = None) -> bool:
    """Report whether a device response contains its whole ACK."""
    return _find_ack(raw, seq) is not None


def parse_response(raw: bytes | bytearray, seq: Optional[int] = None) -> Optional[Ack]:
    """Parse a device response, or return None until its ACK has fully arrived.

    Commands such as `help` and `script list` send plain text before the ACK.
    That text never contains STX, so the first STX marks the start of the ACK.
    With `seq`, ACKs for other commands are skipped, such as the late error ACK
    of a command that `stop` interrupted.
    """
    found = _find_ack(raw, seq)
    if found is None:
        return None
    text_start, start = found
    ack = parse_ack(raw[start : start + ACK_LEN])
    return replace(ack, text=raw[text_start:start].decode("utf-8", errors="replace"))
