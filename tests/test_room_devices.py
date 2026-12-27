"""Unit tests for the fail-closed room-device interface."""
import unittest

from core.room_devices import control_device, register_adapter, unregister_adapter
from actions.room_control import TOOL, room_control


class FakeAdapter:
    def __init__(self):
        self.commands = []

    def control(self, command):
        self.commands.append(command)
        return {"ok": True, "message": f"fake device received {command}"}


class RoomDeviceTests(unittest.TestCase):
    def tearDown(self):
        unregister_adapter("light")
        unregister_adapter("ac")

    def test_room_control_action_is_discoverable(self):
        self.assertEqual(TOOL["name"], "room_control")
        self.assertTrue(callable(TOOL["handler"]))
        self.assertEqual(TOOL["parameters"]["required"], ["device", "command"])

    def test_action_reports_unconfigured_hardware_honestly(self):
        result = room_control({"device": "ac", "command": "on"})
        self.assertIn("not connected", result.lower())

    def test_unconfigured_device_never_claims_success(self):
        result = control_device("light", "on")
        self.assertFalse(result["ok"])
        self.assertIn("not connected", result["message"])

    def test_registered_adapter_receives_command(self):
        adapter = FakeAdapter()
        register_adapter("light", adapter)
        result = control_device("light", "off")
        self.assertTrue(result["ok"])
        self.assertEqual(adapter.commands, ["off"])

    def test_invalid_device_is_rejected(self):
        result = control_device("heater", "on")
        self.assertFalse(result["ok"])

    def test_adapter_exception_fails_closed(self):
        class BrokenAdapter:
            def control(self, command):
                raise RuntimeError("network down")

        register_adapter("ac", BrokenAdapter())
        result = control_device("ac", "on")
        self.assertFalse(result["ok"])
        self.assertIn("communication failed", result["message"])

    def test_truthy_non_boolean_success_is_rejected(self):
        class AmbiguousAdapter:
            def control(self, command):
                return {"ok": "false", "message": "not actually successful"}

        register_adapter("light", AmbiguousAdapter())
        result = control_device("light", "on")
        self.assertFalse(result["ok"])
        self.assertIn("invalid response", result["message"])

    def test_missing_success_flag_is_rejected(self):
        class IncompleteAdapter:
            def control(self, command):
                return {"message": "command sent"}

        register_adapter("ac", IncompleteAdapter())
        result = control_device("ac", "off")
        self.assertFalse(result["ok"])


if __name__ == "__main__":
    unittest.main()
