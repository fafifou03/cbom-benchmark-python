from Crypto.PublicKey import ECC
from Crypto.Signature import eddsa
from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    prefix = "Ed2"
    suffix = "5519"
    selected = prefix + suffix
    key = ECC.generate(curve=selected)
    sig = eddsa.new(key, "rfc8032").sign(message)
    verifier = eddsa.new(key.public_key(), "rfc8032")
    verifier.verify(message, sig)
    reject(lambda: verifier.verify(changed, sig))
