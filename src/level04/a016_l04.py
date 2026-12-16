from common import bridge, check


def run():
    registry = {1: "SM3"}
    check(bridge.bridge_op016((registry[1]).encode("ascii")) == 1)
