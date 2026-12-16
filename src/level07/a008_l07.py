from Crypto.PublicKey import ECC
from Crypto.Signature import eddsa
from common import bridge, check, changed, get_random_bytes, message, reject
from pathlib import Path


def run():
    value = Path("config/a008_l07.txt").read_text(encoding="ascii").strip()
    key = ECC.generate(curve=value)
    sig = eddsa.new(key, "rfc8032").sign(message)
    verifier = eddsa.new(key.public_key(), "rfc8032")
    verifier.verify(message, sig)
    reject(lambda: verifier.verify(changed, sig))
