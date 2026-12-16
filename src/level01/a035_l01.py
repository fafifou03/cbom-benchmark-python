from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    check(bridge.bridge_kem(("FrodoKEM-640-AES").encode("ascii")) == 1)
