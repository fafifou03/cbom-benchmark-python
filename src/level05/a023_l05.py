from common import check, get_random_bytes, message
from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad


def apply(selected):
    key = get_random_bytes(selected)
    iv = get_random_bytes(DES.block_size)
    enc = DES.new(key, DES.MODE_CBC, iv=iv)
    sealed = enc.encrypt(pad(message, DES.block_size))
    dec = DES.new(key, DES.MODE_CBC, iv=iv)
    check(unpad(dec.decrypt(sealed), DES.block_size) == message)


def run():
    apply(8)
