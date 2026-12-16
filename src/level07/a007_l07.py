from Crypto.PublicKey import ECC
from Crypto.Protocol.DH import key_agreement
from common import bridge, check, changed, get_random_bytes, message, reject
from pathlib import Path


def run():
    value = Path("config/a007_l07.txt").read_text(encoding="ascii").strip()
    alice = ECC.generate(curve=value)
    bob = ECC.generate(curve=value)
    a = key_agreement(static_priv=alice, static_pub=bob.public_key(), kdf=bytes)
    b = key_agreement(static_priv=bob, static_pub=alice.public_key(), kdf=bytes)
    check(a and a == b)
