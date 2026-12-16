from Crypto.PublicKey import ECC
from Crypto.Signature import eddsa
from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    registry = {1: "Ed25519"}
    key = ECC.generate(curve=registry[1])
    sig = eddsa.new(key, "rfc8032").sign(message)
    verifier = eddsa.new(key.public_key(), "rfc8032")
    verifier.verify(message, sig)
    reject(lambda: verifier.verify(changed, sig))
