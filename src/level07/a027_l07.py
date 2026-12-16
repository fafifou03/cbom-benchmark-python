import hashlib
from common import bridge, check, changed, get_random_bytes, message, reject
from pathlib import Path


def run():
    value = Path("config/a027_l07.txt").read_text(encoding="ascii").strip()
    check(
        hashlib.new(value, message).hexdigest()
        == "a9993e364706816aba3e25717850c26c9cd0d89d"
    )
