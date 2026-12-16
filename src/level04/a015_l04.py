from common import bridge, check


def run():
    registry = {1: "SM2"}
    check(bridge.bridge_op015((registry[1]).encode("ascii")) == 1)
