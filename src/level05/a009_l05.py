from common import check, message
import hashlib


def apply(selected):
    check(
        hashlib.new(selected, message).hexdigest()
        == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    )


def run():
    apply("sha256")
