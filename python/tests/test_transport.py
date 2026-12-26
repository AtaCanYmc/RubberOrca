import asyncio
import sys
import types
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from rubberorca.protocol import ETX, STX, VERSION, ProtocolError, build_frame
from rubberorca.transport import send_ble_frame, send_command, send_serial_frame

ACK = bytes([STX, VERSION, 1, 1, 0, ETX])
FRAME = build_frame("script list", seq=1)
STOP_ACK = bytes([STX, VERSION, 0, 1, 0, ETX])
STOPPED_ACK = bytes([STX, VERSION, 1, 0, 1, ETX])
LISTING = b"demo.orca (42 B)\nlonger-script-name.txt (1024 B)\n"


def fake_serial(incoming: bytes):
    class Serial:
        def __init__(self, *_args, **_kwargs):
            self.rx = bytearray()

        def __enter__(self):
            return self

        def __exit__(self, *_exc):
            return False

        def reset_input_buffer(self):
            self.rx.clear()

        def write(self, _data):
            self.rx.extend(incoming)

        def flush(self):
            pass

        @property
        def in_waiting(self):
            return len(self.rx)

        def read(self, size=1):
            out = bytes(self.rx[:size])
            del self.rx[:size]
            return out

    return patch.dict(sys.modules, {"serial": types.SimpleNamespace(Serial=Serial)})


def fake_bleak(chunks):
    class BleakClient:
        def __init__(self, *_args, **_kwargs):
            pass

        async def __aenter__(self):
            return self

        async def __aexit__(self, *_exc):
            return False

        async def start_notify(self, _uuid, callback):
            self.callback = callback

        async def write_gatt_char(self, _uuid, _data, response):
            async def notify():
                for chunk in chunks:
                    self.callback(None, bytearray(chunk))
                    await asyncio.sleep(0)

            self.task = asyncio.ensure_future(notify())

    module = types.SimpleNamespace(BleakClient=BleakClient, BleakScanner=None)
    return patch.dict(sys.modules, {"bleak": module})


class TestTextBeforeAck(unittest.TestCase):
    def test_serial_returns_text_and_ack(self):
        with fake_serial(LISTING + ACK):
            ack = send_serial_frame(FRAME, port="p", timeout=0.2)
        self.assertEqual((ack.seq, ack.ok, ack.code), (1, True, 0))
        self.assertEqual(ack.text, LISTING.decode())

    def test_ble_returns_text_and_ack(self):
        chunks = [LISTING[i : i + 20] for i in range(0, len(LISTING), 20)] + [ACK]
        with fake_bleak(chunks):
            ack = asyncio.run(send_ble_frame(FRAME, address="a", timeout=0.2))
        self.assertTrue(ack.ok)
        self.assertEqual(ack.text, LISTING.decode())

    def test_plain_ack_has_no_text(self):
        with fake_serial(ACK):
            self.assertEqual(send_serial_frame(FRAME, port="p", timeout=0.2).text, "")

    def test_serial_text_without_ack_times_out(self):
        with fake_serial(LISTING), self.assertRaisesRegex(ProtocolError, "Timed out"):
            send_serial_frame(FRAME, port="p", timeout=0.05)


class TestStopSkipsInterruptedAck(unittest.TestCase):
    def test_serial(self):
        with fake_serial(STOPPED_ACK + STOP_ACK):
            ack = send_command("stop", port="p", timeout=0.2, seq=1)
        self.assertEqual((ack.seq, ack.ok, ack.text), (0, True, ""))

    def test_ble(self):
        with fake_bleak([STOPPED_ACK, STOP_ACK]):
            ack = send_command("stop", address="a", timeout=0.2, seq=1)
        self.assertEqual((ack.seq, ack.ok, ack.text), (0, True, ""))


if __name__ == "__main__":
    unittest.main()
