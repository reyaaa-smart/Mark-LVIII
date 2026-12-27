# BARDI / Tuya integration decision guide

Status: research only. No cloud credentials or device identifiers belong in this file.

## Selected devices

- Light: BARDI Smart Light Bulb 12W RGBWW.
- AC: BARDI Universal IR Remote 12M.
- JARVIS currently exposes `room_control`, but no real vendor adapter is enabled. The adapter registry intentionally fails closed.

## What the vendor documentation establishes

BARDI's FAQ says its ecosystem is powered by Tuya and points developers to Tuya's API documentation. The same FAQ says BARDI does not recommend open API use. It also contains an answer stating that Tuya access for a custom cloud integration may require a Tuya subscription; the quoted price in that FAQ may be outdated and must be confirmed with BARDI/Tuya before any commitment.

Tuya's current cloud setup guide requires a Smart Home cloud project, an IoT Core plan, API service authorization, and account/device linking. Its documented account QR flow names Tuya or SmartLife apps. Tuya separately documents linking an OEM app, but that requires the OEM app to be registered/available in the project. Therefore, "BARDI is powered by Tuya" does not prove that an ordinary BARDI Smart Home consumer account can be linked to an independent Tuya cloud project.

## Required compatibility gate — do not skip

Before writing or enabling a cloud adapter, obtain confirmation for the exact app and account type used to pair the devices:

1. Ask BARDI technical support whether a normal BARDI Smart Home app account can be linked to a third-party Tuya Smart Home cloud project for personal device control.
2. If yes, ask which linking method is supported (Tuya app account QR authorization, OEM app linking, or another officially supported method), which data center to select, and whether there are subscription or recurring fees.
3. Ask whether both the BARDI 12W RGBWW bulb and BARDI Universal IR Remote 12M expose the required cloud control functions to that account.
4. For the IR remote, verify how the AC state is represented. An IR blaster usually sends remote commands; it may not know the AC's actual current state unless the device/app provides feedback. JARVIS must not claim a confirmed AC state from an unverified IR transmission.

If BARDI cannot confirm account linking, do not reverse-engineer the BARDI app or use private app endpoints. Keep the adapter disabled and choose a documented supported integration path instead.

## Tuya cloud project checklist (only after BARDI confirms compatibility)

- Create a Tuya Cloud project with Development Method set to Smart Home.
- Confirm the correct data center for the app account region.
- Confirm the required IoT Core plan and API services; check current pricing before subscribing.
- Link the supported app/account using the method confirmed by BARDI.
- Confirm that both devices appear in the project's device list.
- Inspect each device's supported functions/status datapoints. Do not guess datapoint codes.
- Store Client ID, Client Secret, user UID, device IDs, and tokens only in ignored local configuration or environment variables. Never commit them or paste secrets into chat.
- Implement separate light and IR-remote adapters only after the above checks pass.
- Test ON/OFF and failure/offline behavior against the real devices. Treat AC state as unknown unless feedback is available.

## Current safe behavior

Until the compatibility gate and real-device tests pass, `room_control` must continue returning "not connected yet". This is expected and safer than reporting a command as successful when no supported control path has been established.

## Reference documentation

- BARDI FAQ: https://faq.bardi.co.id/Faq/search/47
- Tuya: Request Tuya Cloud API Key: https://developer.tuya.com/en/docs/developer/apply-cloud-api-key?id=Kff30z8sv62ah
- Tuya: Link Devices (OEM app and Tuya app account methods): https://developer.tuya.com/en/docs/iot/link-devices?_source=654dc17178642cba377df7eaa5dfc3c5&id=Ka471nu1sfmkl
