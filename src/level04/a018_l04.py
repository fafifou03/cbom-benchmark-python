from common import bridge, check


def run():
    registry = {1: "TWOFISH"}
    check(bridge.bridge_block((registry[1]).encode("ascii")) == 1)
