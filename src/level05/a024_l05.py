from Crypto.Cipher import DES3
from Crypto.Util.Padding import pad, unpad
from common import bridge, check, changed, get_random_bytes, message, reject


def apply(selected):
    key = get_random_bytes(selected)
    iv = get_random_bytes(DES3.block_size)
    enc = DES3.new(key, DES3.MODE_CBC, iv=iv)
    sealed = enc.encrypt(pad(message, DES3.block_size))
    dec = DES3.new(key, DES3.MODE_CBC, iv=iv)
    check(unpad(dec.decrypt(sealed), DES3.block_size) == message)


def run():
    apply(24)
