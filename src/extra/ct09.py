from common import check, get_random_bytes, message
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad


def padding():
    return "pkcs7"


def run():
    key = get_random_bytes(16)
    iv = get_random_bytes(AES.block_size)
    enc = AES.new(key, AES.MODE_CBC, iv=iv)
    sealed = enc.encrypt(pad(message, AES.block_size, style=padding()))
    dec = AES.new(key, AES.MODE_CBC, iv=iv)
    check(unpad(dec.decrypt(sealed), AES.block_size, style=padding()) == message)
