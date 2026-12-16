from common import changed, message, reject
from Crypto.PublicKey import ECC
from Crypto.Signature import eddsa


def apply(selected):
    key = ECC.generate(curve=selected)
    sig = eddsa.new(key, "rfc8032").sign(message)
    verifier = eddsa.new(key.public_key(), "rfc8032")
    verifier.verify(message, sig)
    reject(lambda: verifier.verify(changed, sig))


def run():
    apply("Ed25519")
