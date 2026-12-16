from Crypto.PublicKey import ECC
from Crypto.Protocol.DH import key_agreement
from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    alice = ECC.generate(curve="Curve25519")
    bob = ECC.generate(curve="Curve25519")
    a = key_agreement(static_priv=alice, static_pub=bob.public_key(), kdf=bytes)
    b = key_agreement(static_priv=bob, static_pub=alice.public_key(), kdf=bytes)
    check(a and a == b)
