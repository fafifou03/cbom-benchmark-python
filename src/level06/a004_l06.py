from common import changed, message, reject
from Crypto.PublicKey import RSA
from Crypto.Hash import SHA256
from Crypto.Signature import pss

from level06.a004_l06_source import selected


def run():
    key = RSA.generate(selected)
    sig = pss.new(key, salt_bytes=32).sign(SHA256.new(message))
    verifier = pss.new(key.public_key(), salt_bytes=32)
    verifier.verify(SHA256.new(message), sig)
    reject(lambda: verifier.verify(SHA256.new(changed), sig))
