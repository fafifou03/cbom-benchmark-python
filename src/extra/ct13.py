from common import check, message
import hashlib


def secondary():
    check(
        hashlib.new("sha256", message).hexdigest()
        == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    )


def run():
    check(
        hashlib.new("sha256", message).hexdigest()
        == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    )
    secondary()
