from Crypto.Hash import RIPEMD160
from common import bridge, check, changed, get_random_bytes, message, reject
from pathlib import Path


def run():
    value = Path("config/a020_l07.txt").read_text(encoding="ascii").strip()
    check(
        ({160: RIPEMD160}[int(value)]).new(message).hexdigest()
        == "8eb208f7e05d987a9b044a8e98c6b087f15a0bfc"
    )
