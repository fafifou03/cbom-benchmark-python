from common import bridge, check


def run():
    check(bridge.bridge_kem(("FrodoKEM-640-AES").encode("ascii")) == 1)
