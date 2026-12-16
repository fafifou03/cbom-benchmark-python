from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from common import bridge, check, changed, get_random_bytes, message, reject
from pathlib import Path


def run():
    value = Path("config/a001_l07.txt").read_text(encoding="ascii").strip()
    key = get_random_bytes(int(value))
    iv = get_random_bytes(AES.block_size)
    enc = AES.new(key, AES.MODE_CBC, iv=iv)
    sealed = enc.encrypt(pad(message, AES.block_size))
    dec = AES.new(key, AES.MODE_CBC, iv=iv)
    check(unpad(dec.decrypt(sealed), AES.block_size) == message)
