from common import check, message
import hashlib
from Crypto.Hash import SHA256


def run():
    check(hashlib.sha256(message).digest() == SHA256.new(message).digest())
