# JARVIS Lite — first run on Windows 10

This guide is for the Windows laptop targeted by this project. It is a setup checklist, not proof that the app has already run successfully on that machine.

## 1. Prepare Python

- Install **64-bit Python 3.11**. The repository's `setup.py` declares Python 3.11 as its minimum supported version.
- During installation, enable **Add Python to PATH**.
- Open PowerShell and check:

```powershell
py -3.11 --version
```

If Windows cannot find that interpreter, fix the Python installation before continuing. Do not use a random newer interpreter just because it is installed; the project currently documents 3.11 as its tested target.

## 2. Get the JARVIS Lite branch

Install Git for Windows, then run:

```powershell
git clone --branch jarvis-lite https://github.com/reyaaa-smart/Mark-LVIII.git
cd Mark-LVIII
```

Confirm the branch:

```powershell
git branch --show-current
```

It should print `jarvis-lite`.

## 3. Create an isolated Python environment

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

If PowerShell blocks activation, you can use the environment's Python directly instead:

```powershell
.\.venv\Scripts\python.exe -m pip install --upgrade pip
```

## 4. Install project dependencies

With the environment active:

```powershell
python setup.py
```

This installs the packages in `requirements.txt` and attempts to install Playwright's Chromium and Firefox browsers. Browser installation is optional for the initial voice/HUD test; the setup script reports if it could not install them.

The full dependency list is large. On an 8 GB laptop, close other heavy apps and allow time for downloads. Do not interrupt pip while it is installing.

## 5. Run the preflight check

```powershell
python check_setup.py
```

Fix any required `[MISSING]` items before launching. The check does not validate the microphone's real-world audio quality, a successful Gemini conversation, or physical smart-device control.

## 6. First launch

```powershell
python main.py
```

Follow the app's setup screen for the Gemini API key. Keep that key private. The app stores local configuration under `config/api_keys.json`; that file is ignored by Git and must never be committed or shared.

For the first launch, test ordinary voice interaction before enabling wake-word standby. Then open the app's WAKE WORD settings and install/download the local **Hey Jarvis** model. The model runs locally after download.

## 7. Test in this order

1. Confirm the app opens without a Python traceback.
2. Confirm the selected microphone receives input and the selected speaker plays the reply.
3. Complete one short English voice conversation.
4. Enable Hey Jarvis and test wake/sleep behavior in a quiet room.
5. Confirm the HUD hides during standby and appears after the wake phrase.
6. Leave room control unconnected until the BARDI account-linking method and both device capabilities have been confirmed.

## Troubleshooting notes

- **No microphone or speaker listed:** check Windows Settings → Privacy & security → Microphone and allow desktop apps to access the microphone; then check Windows Sound input/output selection.
- **PowerShell activation blocked:** use the direct `.venv\Scripts\python.exe` commands shown above; do not weaken system-wide execution policy just for this project.
- **A package install fails:** copy the final error lines (remove any private paths or tokens) and diagnose the specific package before rerunning setup.
- **Wake phrase does not work:** verify the wake model is installed in the app settings and that the correct microphone is selected. Test in a quiet room first.
- **Light or AC commands say not connected:** this is expected until a supported adapter is implemented and verified against the actual hardware. Do not treat the voice response as evidence that a device changed state.

## What this guide does not claim

The repository has not yet been runtime-tested on the target Windows laptop. Passing `check_setup.py` is only a preflight result. Microphone, speaker, Gemini session, wake phrase, HUD behavior, and physical BARDI control each need separate real-device verification.
