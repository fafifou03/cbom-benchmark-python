from Crypto.PublicKey import RSA
from Crypto.Hash import SHA256
from Crypto.Cipher import PKCS1_OAEP
from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    registry = {1: 2048}
    key = RSA.generate(registry[1])
    sealed = PKCS1_OAEP.new(key.public_key(), hashAlgo=SHA256).encrypt(message)
    check(PKCS1_OAEP.new(key, hashAlgo=SHA256).decrypt(sealed) == message)
