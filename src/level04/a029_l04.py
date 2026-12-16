from common import bridge, check


def run():
    registry = {1: "ML-KEM-768"}
    check(bridge.bridge_kem((registry[1]).encode("ascii")) == 1)
