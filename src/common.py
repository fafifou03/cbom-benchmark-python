import ctypes
import os
from pathlib import Path
from Crypto.Random import get_random_bytes

if os.name == "nt":
    for var in ("NATIVE_ROOT", "OQS_ROOT"):
        if var in os.environ:
            os.add_dll_directory(str(Path(os.environ[var]) / "bin"))
bridge = ctypes.CDLL(os.environ["BRIDGE"])
bridge.bridge_start()
message = b"abc"
changed = b"abd"


def check(ok):
    if not ok:
        raise ValueError("Unexpected result")


def reject(operation):
    try:
        operation()
    except ValueError:
        return
    raise ValueError("Accepted modified input")
