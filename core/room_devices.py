"""Small, fail-closed interface for JARVIS Lite room devices.

Vendor/network integrations are deliberately kept behind this interface.
The BARDI bulb and BARDI IR Remote are selected hardware, but their account
binding and control transport have not yet been verified on the user's setup.
"""
from __future__ import annotations

from typing import Any, Protocol


class RoomDeviceAdapter(Protocol):
    def control(self, command: str) -> dict[str, Any]:
        """Return {'ok': bool, 'message': str}; never fake a successful action."""


_adapters: dict[str, RoomDeviceAdapter] = {}


def register_adapter(device: str, adapter: RoomDeviceAdapter) -> None:
    """Register a verified device adapter (normally during app startup)."""
    key = str(device or "").strip().lower()
    if key not in {"light", "ac"}:
        raise ValueError("device must be 'light' or 'ac'")
    if not callable(getattr(adapter, "control", None)):
        raise TypeError("adapter must provide control(command)")
    _adapters[key] = adapter


def unregister_adapter(device: str) -> None:
    _adapters.pop(str(device or "").strip().lower(), None)


def control_device(device: str, command: str) -> dict[str, Any]:
    """Dispatch only to a registered, verified adapter.

    Until the BARDI/Tuya connection is configured, commands safely return
    unavailable. This prevents a voice response from claiming the light/AC
    changed when no physical command was sent.
    """
    key = str(device or "").strip().lower()
    action = str(command or "").strip().lower()
    if key not in {"light", "ac"}:
        return {"ok": False, "message": "Unknown room device."}
    if action not in {"on", "off", "status"}:
        return {"ok": False, "message": "Unsupported room-device command."}

    adapter = _adapters.get(key)
    if adapter is None:
        names = {
            "light": "BARDI Smart Light Bulb 12W RGBWW",
            "ac": "air conditioner through BARDI Universal IR Remote 12M",
        }
        return {
            "ok": False,
            "message": (
                f"{names[key]} is selected but not connected yet. "
                "The device adapter and account authorization still need setup."
            ),
        }
    try:
        result = adapter.control(action)
        # Treat only an explicit boolean True as success. Values such as the
        # string "false", 1, or a missing status must never be spoken as success.
        if (not isinstance(result, dict)
                or type(result.get("ok")) is not bool
                or not isinstance(result.get("message", ""), str)):
            return {"ok": False, "message": "Device adapter returned an invalid response."}
        return result
    except Exception as exc:
        return {
            "ok": False,
            "message": f"Device communication failed ({type(exc).__name__}).",
        }
