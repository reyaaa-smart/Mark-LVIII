"""Room-device controls for the JARVIS Lite bedroom setup.

This action is intentionally fail-closed: until a real BARDI/Tuya adapter is
configured and verified, it reports that hardware control is unavailable rather
than pretending a light or AC was switched.
"""
from __future__ import annotations

from typing import Any


def room_control(parameters: dict, player=None) -> str:
    args = dict(parameters or {})
    device = str(args.get("device") or "").strip().lower()
    command = str(args.get("command") or "").strip().lower()

    if device not in {"light", "ac"}:
        return "Room control needs device='light' or device='ac'."
    if command not in {"on", "off", "status"}:
        return "Room control needs command='on', 'off', or 'status'."

    # Import lazily so the rest of JARVIS can start even if room-control
    # configuration is absent or a future vendor SDK is not installed.
    try:
        from core.room_devices import control_device
        result = control_device(device=device, command=command)
    except Exception as exc:
        return f"Room device control is unavailable: {type(exc).__name__}: {exc}"

    if result.get("ok"):
        return str(result.get("message") or "Room device command completed.")
    return str(result.get("message") or "Room device is not configured yet.")


TOOL = {
    "name": "room_control",
    "description": (
        "Control the user's bedroom devices only when a real device adapter is configured. "
        "device='light' is the BARDI 12W RGBWW smart bulb; device='ac' is the air conditioner "
        "through the BARDI Universal IR Remote 12M. command='on' or 'off' changes power; "
        "command='status' checks whether control is configured. Never claim a device changed "
        "state unless the tool confirms it. If unavailable, explain that setup is still pending."
    ),
    "brief": "Control bedroom light or AC: device light/ac; command on/off/status.",
    "tier": "core",
    "parameters": {
        "type": "OBJECT",
        "properties": {
            "device": {
                "type": "STRING",
                "enum": ["light", "ac"],
                "description": "light = BARDI 12W RGBWW bulb; ac = AC via BARDI IR Remote 12M",
            },
            "command": {
                "type": "STRING",
                "enum": ["on", "off", "status"],
                "description": "Requested power command or configuration status check",
            },
        },
        "required": ["device", "command"],
    },
    "handler": room_control,
}
