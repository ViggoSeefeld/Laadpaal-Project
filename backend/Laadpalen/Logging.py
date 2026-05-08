import json
from datetime import datetime


class Laadpaal:
    def __init__(self, id, location, status, power_output):
        self._id = id
        self._location = location
        self._status = status
        self._power_output = power_output

        self._history = []
        self._log_file = f"laadpaal_{self._id}.log"

    # =========================
    # HOOFDFUNCTIE
    # =========================
    def ontvang_bytes(self, raw_bytes: bytes):
        """
        Ontvang ruwe RS-485 data
        """

        timestamp = datetime.now().isoformat()

        entry = {
            "timestamp": timestamp,
            "raw_hex": raw_bytes.hex(),
            "parsed": None,
            "valid": False
        }

        try:
            frame = self._parse_frame(raw_bytes)
            packet = self._parse_packet(frame["payload"])
            command = self._parse_command(packet["data"])

            entry["parsed"] = {
                "frame": frame,
                "packet": packet,
                "command": command
            }

            entry["valid"] = True

            # Optioneel: update status
            self._handle_command(command)

        except Exception as e:
            entry["error"] = str(e)

        self._history.append(entry)
        self._log(entry)

    # =========================
    # FRAME PARSING
    # =========================
    def _parse_frame(self, data: bytes):
        if data[0] != 0x02:
            raise ValueError("Invalid SoF")

        if data[-2:] != b"\x03\xff":
            raise ValueError("Invalid EoF")

        payload = data[1:-6]
        checksum = data[-6:-4]
        parity = data[-4:-2]

        # decode ascii payload → echte bytes
        payload_bytes = bytes.fromhex(payload.decode())

        # checksum check
        calc_checksum = sum(payload_bytes) % 256
        recv_checksum = int(checksum.decode(), 16)

        if calc_checksum != recv_checksum:
            raise ValueError("Checksum mismatch")

        # parity check
        calc_parity = 0
        for b in payload_bytes:
            calc_parity ^= b

        recv_parity = int(parity.decode(), 16)

        if calc_parity != recv_parity:
            raise ValueError("Parity mismatch")

        return {
            "payload_raw": payload.decode(),
            "payload": payload_bytes
        }

    # =========================
    # PACKET PARSING
    # =========================
    def _parse_packet(self, payload_bytes: bytes):
        hex_str = payload_bytes.hex().upper()

        dst = int(hex_str[0:2], 16)
        src = int(hex_str[2:4], 16)
        data = hex_str[4:]

        return {
            "destination": dst,
            "source": src,
            "data": data
        }

    # =========================
    # COMMAND PARSING
    # =========================
    def _parse_command(self, data: str):
        cmd = int(data[0:2], 16)
        params = data[2:]

        return {
            "command": cmd,
            "params": params
        }

    # =========================
    # COMMAND HANDLER
    # =========================
    def _handle_command(self, cmd):
        command = cmd["command"]
        params = cmd["params"]

        # Voorbeeld: belangrijke commands
        if command == 0x26:
            self._status = "STATE_UPDATE"

        elif command == 0x21:
            self._status = "HEARTBEAT"

        elif command == 0x6A:
            self._status = "CHARGING_STATE"

        elif command == 0x23:
            self._status = "METER_START"

        elif command == 0x24:
            self._status = "METER_END"

    # =========================
    # LOGGING
    # =========================
    def _log(self, entry):
        def serialize(obj):
            if isinstance(obj, bytes):
                return obj.hex()
            return obj
        with open(self._log_file, "a") as f:
            f.write(json.dumps(entry, default=serialize) + "\n")

    # =========================
    # DEBUG
    # =========================
    def get_history(self):
        return self._history