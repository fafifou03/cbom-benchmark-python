from common import changed, message, reject
from Crypto.PublicKey import ECC
from Crypto.Hash import SHA256
from Crypto.Signature import DSS

from level06.a005_l06_source import selected


def run():
    key = ECC.generate(curve=selected)
    sig = DSS.new(key, "fips-186-3").sign(SHA256.new(message))
    verifier = DSS.new(key.public_key(), "fips-186-3")
    verifier.verify(SHA256.new(message), sig)
    reject(lambda: verifier.verify(SHA256.new(changed), sig))
