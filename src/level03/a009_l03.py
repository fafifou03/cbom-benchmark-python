from common import check, message
import hashlib


def run():
    prefix = "sha"
    suffix = "256"
    selected = prefix + suffix
    check(
        hashlib.new(selected, message).hexdigest()
        == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    )
