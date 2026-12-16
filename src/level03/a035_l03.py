from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    prefix = "FrodoKEM"
    suffix = "-640-AES"
    selected = prefix + suffix
    check(bridge.bridge_kem((selected).encode("ascii")) == 1)
