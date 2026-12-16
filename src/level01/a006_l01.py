from common import check
from Crypto.PublicKey import ECC
from Crypto.Protocol.DH import key_agreement


def run():
    alice = ECC.generate(curve="P-384")
    bob = ECC.generate(curve="P-384")
    a = key_agreement(static_priv=alice, static_pub=bob.public_key(), kdf=bytes)
    b = key_agreement(static_priv=bob, static_pub=alice.public_key(), kdf=bytes)
    check(a and a == b)
