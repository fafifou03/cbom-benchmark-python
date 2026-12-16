from common import check, get_random_bytes, message
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad


def mode():
    return AES.MODE_CBC


def run():
    key = get_random_bytes(16)
    iv = get_random_bytes(AES.block_size)
    enc = AES.new(key, mode(), iv=iv)
    sealed = enc.encrypt(pad(message, AES.block_size))
    dec = AES.new(key, mode(), iv=iv)
    check(unpad(dec.decrypt(sealed), AES.block_size) == message)
