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

## Selected room hardware

- Light: BARDI Smart Light Bulb 12W RGBWW (Wi-Fi/Bluetooth, E27, 2.4 GHz Wi-Fi).
- AC: BARDI Universal IR Remote 12M (Wi-Fi control, infrared blaster).

The product family uses BARDI's Tuya-based platform, but this does not by itself prove that a user's BARDI app account can be authorized through a particular Tuya developer project or that the devices expose the same datapoints. Verify the account-linking and device-control route before enabling physical commands.

## Room-control code status

- `actions/room_control.py` exposes a single JARVIS tool for light/AC ON, OFF, and STATUS.
- `core/room_devices.py` provides a small adapter registry so light and AC integrations stay independent.
- The interface is fail-closed: until a verified adapter is registered, it reports that the device is not connected and never claims a command succeeded.
- `tests/test_room_devices.py` covers the unconfigured state, adapter dispatch, invalid devices, and adapter failures.
- `config/room_devices.json` is ignored by Git and must never be committed if later used for local device IDs or credentials.

Do not connect mains wiring directly as a DIY step. Use the bulb's normal fitting and have any mains-side work handled by a qualified adult/electrician.

## Release checklist

1. Run `python check_setup.py` on the target Windows laptop and fix required failures.
2. Launch the app and verify the microphone, speaker, and Gemini Live session.
3. Install/download the Hey Jarvis model from the app and test wake/sleep cycles.
4. Confirm that the HUD stays hidden in standby and returns on wake.
5. Verify BARDI/Tuya account authorization and supported datapoints for both selected devices.
6. Implement and register separate BARDI bulb and IR-remote adapters.
7. Test ON/OFF commands against the real devices and document recovery behavior if a device is offline.

A release is complete only after the checks above pass on the target laptop and the actual room devices.
## BARDI/Tuya integration research

- Added `docs/BARDI_TUYA_INTEGRATION.md` with the compatibility gate, vendor questions, cloud setup checklist, credential-handling rules, and AC IR feedback caveat.
- Research confirms BARDI describes its platform as Tuya-based but does not recommend open API use. Tuya's documented cloud setup requires a Smart Home project, an IoT Core plan, API authorization, and supported app/account linking.
- A BARDI consumer account is not assumed to be linkable just because the platform is Tuya-based. BARDI must confirm the supported account-linking method for the exact BARDI Smart Home app/account before a cloud adapter is implemented.
- No API keys, account credentials, or device IDs have been added to the repository. Physical control remains disabled until compatibility and real-device tests pass.

## Windows first-run guide

- Added `docs/WINDOWS_FIRST_RUN.md` with the Windows 10 setup sequence: Python 3.11, branch clone, virtual environment, dependency installation, preflight, first launch, microphone permissions, and staged wake-word testing.
- The guide distinguishes setup/preflight from actual runtime verification. No Windows laptop test has been claimed or recorded.

## Room-device acceptance test plan

- Added `docs/ROOM_DEVICE_TEST_PLAN.md` with separate acceptance tests for the BARDI bulb and AC IR control.
- The plan explicitly distinguishes a sent IR command from confirmed AC state, and keeps all vendor/account assumptions behind an official compatibility check.
