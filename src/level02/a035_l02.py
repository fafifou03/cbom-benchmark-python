from common import bridge, check


def run():
    selected = "FrodoKEM-640-AES"
    check(bridge.bridge_kem((selected).encode("ascii")) == 1)
