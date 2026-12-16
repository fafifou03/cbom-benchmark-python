from common import bridge, check


def run():
    registry = {1: "FrodoKEM-640-AES"}
    check(bridge.bridge_kem((registry[1]).encode("ascii")) == 1)
