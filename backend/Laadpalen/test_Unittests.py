import pytest
from Logging import Laadpaal


# =========================
# 1. Test: geldig frame wordt geparsed
# =========================
def test_parse_valid_frame():
    lp = Laadpaal("1", "Leiden", "idle", 0)

    # payload = "800121" → bytes: 0x80 0x01 0x21
    payload_ascii = b"800121"
    payload_bytes = bytes.fromhex(payload_ascii.decode())

    checksum = sum(payload_bytes) % 256
    parity = 0
    for b in payload_bytes:
        parity ^= b

    frame = (
        b"\x02"
        + payload_ascii
        + f"{checksum:02X}".encode()
        + f"{parity:02X}".encode()
        + b"\x03\xff"
    )

    result = lp._parse_frame(frame)

    assert result["payload"] == payload_bytes


# =========================
# 2. Test: foutieve checksum wordt afgekeurd
# =========================
def test_invalid_checksum():
    lp = Laadpaal("1", "Leiden", "idle", 0)

    frame = b"\x02800121FFFF03\xff"  # verkeerde checksum/parity

    with pytest.raises(ValueError):
        lp._parse_frame(frame)


# =========================
# 3. Test: packet parsing (adres + data)
# =========================
def test_parse_packet():
    lp = Laadpaal("1", "Leiden", "idle", 0)

    payload_bytes = bytes.fromhex("800121")

    packet = lp._parse_packet(payload_bytes)

    assert packet["destination"] == 0x80
    assert packet["source"] == 0x01
    assert packet["data"] == "21"


# =========================
# 4. Test: command parsing
# =========================
def test_parse_command():
    lp = Laadpaal("1", "Leiden", "idle", 0)

    command = lp._parse_command("260102")

    assert command["command"] == 0x26
    assert command["params"] == "0102"


# =========================
# 5. Test: volledige flow (ontvang_bytes)
# =========================
def test_ontvang_bytes_valid_flow(tmp_path):
    lp = Laadpaal("1", "Leiden", "idle", 0)

    # Zorg dat logbestand tijdelijk is
    lp._log_file = tmp_path / "test.log"

    payload_ascii = b"800121"
    payload_bytes = bytes.fromhex(payload_ascii.decode())

    checksum = sum(payload_bytes) % 256
    parity = 0
    for b in payload_bytes:
        parity ^= b

    frame = (
        b"\x02"
        + payload_ascii
        + f"{checksum:02X}".encode()
        + f"{parity:02X}".encode()
        + b"\x03\xff"
    )

    lp.ontvang_bytes(frame)

    history = lp.get_history()

    assert len(history) == 1
    assert history[0]["valid"] is True
    assert history[0]["parsed"]["command"]["command"] == 0x21
