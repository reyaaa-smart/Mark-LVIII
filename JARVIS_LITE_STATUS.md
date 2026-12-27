# JARVIS Lite — project status

This branch narrows the Mark LVIII project toward a small, always-available bedroom assistant.

## Current target

- Windows 10 on the user's HP ProBook 440 G3 (Core i5-6200U, 8 GB RAM).
- Wake phrase: "Hey Jarvis".
- The HUD appears after the wake phrase and can be hidden while idle.
- English voice interaction.
- Initial room controls only: light ON/OFF and AC ON/OFF.
- Keep the implementation modular so additional features can be added later without expanding the first release.

## Changes already present on this branch

- Qt signals marshal HUD show/hide requests through the UI object.
- The HUD is hidden when the assistant enters wake-word standby.
- The wake-word detector runs inference in its own background thread.
- Wake word is enabled by default in a fresh configuration.
- OpenWakeWord is declared in requirements; its model files are downloaded from the app's wake-word setup flow.
- `check_setup.py` provides a local preflight check for Python, core packages, audio devices, Gemini configuration, and wake-word readiness.
- `.gitignore` excludes the API configuration and other credential/session files. Never commit `config/api_keys.json`.

## Not yet verified

No Windows runtime test has been performed from this repository branch. In particular, microphone capture, speaker playback, the wake phrase, reconnect behavior, and HUD show/hide still need to be tested on the target laptop.

## Hardware dependency for room control

Light and AC control cannot be completed safely or reliably until the actual devices are identified:

- Light: smart bulb or a certified smart plug compatible with the lamp.
- AC: an IR blaster compatible with the AC remote/protocol, or another supported control interface.

Do not connect mains wiring directly as a DIY step. Use certified plug-in devices or have mains-side work handled by a qualified adult/electrician. Once the exact models are known, implement and test the matching driver behind a small room-control interface. Until then, do not pretend that a software-only command has physically switched a device.

## Release checklist

1. Run `python check_setup.py` on the target Windows laptop and fix required failures.
2. Launch the app and verify the microphone, speaker, and Gemini Live session.
3. Install/download the Hey Jarvis model from the app and test wake/sleep cycles.
4. Confirm that the HUD stays hidden in standby and returns on wake.
5. Identify the exact light and AC hardware, then implement their drivers.
6. Test ON/OFF commands against the real devices and document recovery behavior if a device is offline.

A release is complete only after the checks above pass on the target laptop and the actual room devices.
