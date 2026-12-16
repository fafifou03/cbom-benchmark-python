from common import check, get_random_bytes, message
from Crypto.Cipher import ARC4

from pathlib import Path


def run():
    value = Path("config/a025_l07.txt").read_text(encoding="ascii").strip()
    key = get_random_bytes(int(value))
    sealed = ARC4.new(key).encrypt(message)
    check(ARC4.new(key).decrypt(sealed) == message)
