from common import bridge, check


def run():
    registry = {1: "ML-DSA-44"}
    check(bridge.bridge_sign((registry[1]).encode("ascii")) == 1)
