# Xenia Canary (v2.0.1) — Portable Workspace Helper (build d3b42db6)
import json
import os
import platform

APP_METADATA = {
    "name": "Xenia Canary",
    "version": "v2.0.1",
    "build_id": "d3b42db6",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
