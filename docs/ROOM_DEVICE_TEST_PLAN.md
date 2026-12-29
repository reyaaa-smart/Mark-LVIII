# Room-device integration and acceptance test plan

This plan is intentionally vendor-neutral until the BARDI devices arrive and their supported account-linking route is confirmed. Do not add guessed Tuya datapoints or private BARDI endpoints.

## Current scope

| JARVIS target | Planned hardware | First-release commands |
| --- | --- | --- |
| `light` | BARDI Smart Light Bulb 12W RGBWW | `on`, `off`, `status` |
| `ac` | Existing air conditioner via BARDI Universal IR Remote 12M | `on`, `off`, `status` |

The room-control tool is only an interface today. No real BARDI adapter is registered, so commands must report that the device is not connected.

## Before implementing an adapter

1. Record the exact product model and app name shown during pairing.
2. Pair each device through the official app and confirm ordinary app control works first.
3. Ask BARDI which official integration method is supported for that app/account. Do not assume a BARDI Smart Home account can be linked to a third-party Tuya cloud project.
4. Confirm whether the method is local or cloud-based, the supported region/data center, required plan/cost, and which device functions/datapoints are available.
5. For the IR remote, confirm the AC brand/model and whether the integration provides actual state feedback or only sends IR commands.
6. Keep credentials and device identifiers local. Never paste secrets into chat or commit them to Git.

## Acceptance tests: smart bulb

- App can switch the bulb on and off before JARVIS integration.
- JARVIS `light on` changes the physical bulb to on.
- JARVIS `light off` changes the physical bulb to off.
- `light status` reports a state only if the adapter receives trustworthy state feedback; otherwise it must say state is unknown or unavailable.
- Disconnect the bulb/network and verify JARVIS reports a communication failure rather than success.
- Restart JARVIS and verify configuration is loaded without exposing credentials in logs.

## Acceptance tests: AC through IR

- First verify the IR remote can control the AC from its official app.
- Confirm the IR remote has a clear path to the AC receiver.
- Test power-on and power-off using the actual AC and document the exact supported commands.
- Do not equate “IR command sent” with “AC is definitely on/off”. Unless state feedback exists, report that the command was sent but the actual AC state is unconfirmed.
- Test what happens when the AC is already on and an ON command is sent, and when it is already off and an OFF command is sent. Many AC remotes use stateful IR commands; avoid blindly assuming a toggle is idempotent.
- Test network loss and report failure honestly.

## JARVIS tool response rules

- A successful response requires the adapter to return `{"ok": true, "message": "..."}` after its documented success condition is met.
- A missing adapter, timeout, malformed response, or exception must return `ok: false`.
- For the AC, distinguish “IR command accepted/sent” from “AC state confirmed”.
- Never say “the light/AC is now on” when only a request was queued or an IR signal was emitted without feedback.

## Test progression

1. Unit tests with fake adapters (software contract only).
2. Integration test with the official supported API/SDK and a test device.
3. Real-device ON/OFF tests while observing the device.
4. Offline/restart/re-authentication tests.
5. Only then enable the relevant adapter for normal voice use.

## Safety

Use the bulb in its normal, correctly rated E27 fitting. Do not open or modify mains-powered devices. Any mains electrical work must be handled by a qualified adult/electrician.
