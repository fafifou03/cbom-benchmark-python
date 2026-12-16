from common import check, message
from Crypto.PublicKey import RSA
from Crypto.Hash import SHA256
from Crypto.Cipher import PKCS1_OAEP


def dispatch(resolve):
    selected = resolve()
    key = RSA.generate(selected)
    sealed = PKCS1_OAEP.new(key.public_key(), hashAlgo=SHA256).encrypt(message)
    check(PKCS1_OAEP.new(key, hashAlgo=SHA256).decrypt(sealed) == message)


def run():
    dispatch(lambda: 2048)
