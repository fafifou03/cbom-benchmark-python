from Crypto.PublicKey import ECC
from Crypto.Hash import SHA256
from Crypto.Signature import DSS
from common import bridge, check, changed, get_random_bytes, message, reject
from pathlib import Path


def run():
    value = Path("config/a005_l07.txt").read_text(encoding="ascii").strip()
    key = ECC.generate(curve=value)
    sig = DSS.new(key, "fips-186-3").sign(SHA256.new(message))
    verifier = DSS.new(key.public_key(), "fips-186-3")
    verifier.verify(SHA256.new(message), sig)
    reject(lambda: verifier.verify(SHA256.new(changed), sig))
