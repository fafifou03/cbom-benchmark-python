from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    units = 8
    selected = units * 2
    key = get_random_bytes(selected)
    iv = get_random_bytes(AES.block_size)
    enc = AES.new(key, AES.MODE_CBC, iv=iv)
    sealed = enc.encrypt(pad(message, AES.block_size))
    dec = AES.new(key, AES.MODE_CBC, iv=iv)
    check(unpad(dec.decrypt(sealed), AES.block_size) == message)
