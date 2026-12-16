from Crypto.PublicKey import ECC
from Crypto.Protocol.DH import key_agreement
from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    registry = {1: "Curve25519"}
    alice = ECC.generate(curve=registry[1])
    bob = ECC.generate(curve=registry[1])
    a = key_agreement(static_priv=alice, static_pub=bob.public_key(), kdf=bytes)
    b = key_agreement(static_priv=bob, static_pub=alice.public_key(), kdf=bytes)
    check(a and a == b)
