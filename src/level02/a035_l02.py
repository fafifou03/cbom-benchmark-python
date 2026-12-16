from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    selected = "FrodoKEM-640-AES"
    check(bridge.bridge_kem((selected).encode("ascii")) == 1)
