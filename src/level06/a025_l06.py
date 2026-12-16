from common import check, get_random_bytes, message
from Crypto.Cipher import ARC4

from level06.a025_l06_source import selected


def run():
    key = get_random_bytes(selected)
    sealed = ARC4.new(key).encrypt(message)
    check(ARC4.new(key).decrypt(sealed) == message)
