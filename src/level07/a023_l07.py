from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad
from common import bridge, check, changed, get_random_bytes, message, reject
from pathlib import Path


def run():
    value = Path("config/a023_l07.txt").read_text(encoding="ascii").strip()
    key = get_random_bytes(int(value))
    iv = get_random_bytes(DES.block_size)
    enc = DES.new(key, DES.MODE_CBC, iv=iv)
    sealed = enc.encrypt(pad(message, DES.block_size))
    dec = DES.new(key, DES.MODE_CBC, iv=iv)
    check(unpad(dec.decrypt(sealed), DES.block_size) == message)
