from Crypto.Cipher import DES3
from Crypto.Util.Padding import pad, unpad
from common import bridge, check, changed, get_random_bytes, message, reject
from pathlib import Path


def run():
    value = Path("config/a024_l07.txt").read_text(encoding="ascii").strip()
    key = get_random_bytes(int(value))
    iv = get_random_bytes(DES3.block_size)
    enc = DES3.new(key, DES3.MODE_CBC, iv=iv)
    sealed = enc.encrypt(pad(message, DES3.block_size))
    dec = DES3.new(key, DES3.MODE_CBC, iv=iv)
    check(unpad(dec.decrypt(sealed), DES3.block_size) == message)
