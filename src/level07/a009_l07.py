import hashlib
from common import bridge, check, changed, get_random_bytes, message, reject
from pathlib import Path


def run():
    value = Path("config/a009_l07.txt").read_text(encoding="ascii").strip()
    check(
        hashlib.new(value, message).hexdigest()
        == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    )
