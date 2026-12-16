from common import check, message
import hashlib


def run():
    first = hashlib.sha256(message).digest()
    check(len(hashlib.sha512(first).digest()) == 64)
