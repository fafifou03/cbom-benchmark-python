from Crypto.PublicKey import RSA
from Crypto.Hash import SHA256
from Crypto.Cipher import PKCS1_OAEP
from common import bridge, check, changed, get_random_bytes, message, reject
from pathlib import Path


def run():
    value = Path("config/a003_l07.txt").read_text(encoding="ascii").strip()
    key = RSA.generate(int(value))
    sealed = PKCS1_OAEP.new(key.public_key(), hashAlgo=SHA256).encrypt(message)
    check(PKCS1_OAEP.new(key, hashAlgo=SHA256).decrypt(sealed) == message)
