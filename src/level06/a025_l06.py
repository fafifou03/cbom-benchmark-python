from Crypto.Cipher import ARC4
from common import bridge, check, changed, get_random_bytes, message, reject
from level06.a025_l06_source import selected


def run():
    key = get_random_bytes(selected)
    sealed = ARC4.new(key).encrypt(message)
    check(ARC4.new(key).decrypt(sealed) == message)
