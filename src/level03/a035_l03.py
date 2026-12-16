from common import bridge, check


def run():
    prefix = "FrodoKEM"
    suffix = "-640-AES"
    selected = prefix + suffix
    check(bridge.bridge_kem((selected).encode("ascii")) == 1)
