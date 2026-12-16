import hashlib
from common import bridge, check, changed, get_random_bytes, message, reject
from pathlib import Path


def run():
    value = Path("config/a026_l07.txt").read_text(encoding="ascii").strip()
    check(hashlib.new(value, message).hexdigest() == "900150983cd24fb0d6963f7d28e17f72")
