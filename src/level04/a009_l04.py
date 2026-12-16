import hashlib
from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    registry = {1: "sha256"}
    check(
        hashlib.new(registry[1], message).hexdigest()
        == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    )
