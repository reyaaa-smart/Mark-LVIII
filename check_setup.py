"""Preflight checks for a local JARVIS / Mark LVIII installation.

Run with: python check_setup.py
This script never prints API keys or other credential values.
"""
from __future__ import annotations

import importlib.util
import json
import platform
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def report(label: str, ok: bool, detail: str = "", *, required: bool = True) -> bool:
    status = "OK" if ok else ("MISSING" if required else "OPTIONAL")
    suffix = f" — {detail}" if detail else ""
    print(f"[{status}] {label}{suffix}")
    return ok or not required


def main() -> int:
    print("JARVIS setup check")
    print("=" * 48)
    failures = 0

    py_ok = sys.version_info >= (3, 10)
    failures += not report(
        "Python version", py_ok,
        f"{platform.python_version()} (3.10+ recommended)"
    )

    modules = {
        "PyQt6": "PyQt6",
        "sounddevice": "sounddevice",
        "NumPy": "numpy",
        "Google GenAI SDK": "google.genai",
        "psutil": "psutil",
    }
    for label, module in modules.items():
        try:
            present = importlib.util.find_spec(module) is not None
        except (ImportError, ModuleNotFoundError, ValueError):
            present = False
        failures += not report(label, present, "install requirements.txt" if not present else "")

    try:
        import sounddevice as sd
        devices = sd.query_devices()
        inputs = [d for d in devices if int(d.get("max_input_channels", 0)) > 0]
        outputs = [d for d in devices if int(d.get("max_output_channels", 0)) > 0]
        report("Audio input", bool(inputs), f"{len(inputs)} input device(s) found")
        report("Audio output", bool(outputs), f"{len(outputs)} output device(s) found")
    except Exception as exc:
        report("Audio devices", False, str(exc)[:180])

    config_path = ROOT / "config" / "api_keys.json"
    has_key = False
    if config_path.is_file():
        try:
            config = json.loads(config_path.read_text(encoding="utf-8"))
            has_key = bool(str(config.get("gemini_api_key") or "").strip())
        except Exception:
            report("API config", False, "config/api_keys.json is not valid JSON")
        else:
            report("Gemini API key", has_key, "configured" if has_key else "not configured")
    else:
        report("API config", False, "create it through the app setup screen")

    try:
        from core.wake_word import is_installed, is_ready
        installed = is_installed()
        ready = is_ready()
        report("OpenWakeWord package", installed, "install requirements.txt", required=False)
        report(
            "Hey Jarvis model", ready,
            "download it from the app's WAKE WORD settings" if not ready else "downloaded",
            required=False,
        )
    except Exception as exc:
        report("Wake-word check", False, str(exc)[:180], required=False)

    print("=" * 48)
    if failures:
        print(f"Setup check found {failures} required issue(s). Fix these before launching JARVIS.")
        return 1
    print("Core preflight checks passed. This does not replace a real microphone / Gemini launch test.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
