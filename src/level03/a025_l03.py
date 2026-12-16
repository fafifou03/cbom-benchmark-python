from common import check, get_random_bytes, message
from Crypto.Cipher import ARC4


def run():
    units = 8
    selected = units * 2
    key = get_random_bytes(selected)
    sealed = ARC4.new(key).encrypt(message)
    check(ARC4.new(key).decrypt(sealed) == message)
