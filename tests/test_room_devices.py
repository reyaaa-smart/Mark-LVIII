"""Unit tests for the fail-closed room-device interface."""
import unittest

from core.room_devices import control_device, register_adapter, unregister_adapter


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


if __name__ == "__main__":
    unittest.main()
