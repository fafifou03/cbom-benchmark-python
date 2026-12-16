from Crypto.Cipher import ARC4
from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    registry = {1: 16}
    key = get_random_bytes(registry[1])
    sealed = ARC4.new(key).encrypt(message)
    check(ARC4.new(key).decrypt(sealed) == message)
