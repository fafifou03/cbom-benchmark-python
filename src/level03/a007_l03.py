from Crypto.PublicKey import ECC
from Crypto.Protocol.DH import key_agreement
from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    prefix = "Curve"
    suffix = "25519"
    selected = prefix + suffix
    alice = ECC.generate(curve=selected)
    bob = ECC.generate(curve=selected)
    a = key_agreement(static_priv=alice, static_pub=bob.public_key(), kdf=bytes)
    b = key_agreement(static_priv=bob, static_pub=alice.public_key(), kdf=bytes)
    check(a and a == b)
