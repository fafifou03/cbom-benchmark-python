from Crypto.PublicKey import RSA
from Crypto.Hash import SHA256
from Crypto.Signature import pss
from common import bridge, check, changed, get_random_bytes, message, reject
from pathlib import Path


def run():
    value = Path("config/a004_l07.txt").read_text(encoding="ascii").strip()
    key = RSA.generate(int(value))
    sig = pss.new(key, salt_bytes=32).sign(SHA256.new(message))
    verifier = pss.new(key.public_key(), salt_bytes=32)
    verifier.verify(SHA256.new(message), sig)
    reject(lambda: verifier.verify(SHA256.new(changed), sig))
