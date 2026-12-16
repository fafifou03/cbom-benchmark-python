from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad
from common import bridge, check, changed, get_random_bytes, message, reject
from level06.a023_l06_source import selected


def run():
    key = get_random_bytes(selected)
    iv = get_random_bytes(DES.block_size)
    enc = DES.new(key, DES.MODE_CBC, iv=iv)
    sealed = enc.encrypt(pad(message, DES.block_size))
    dec = DES.new(key, DES.MODE_CBC, iv=iv)
    check(unpad(dec.decrypt(sealed), DES.block_size) == message)
