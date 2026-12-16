from common import bridge, check


def run():
    registry = {1: "WHIRLPOOL"}
    check(bridge.bridge_op022((registry[1]).encode("ascii")) == 1)
