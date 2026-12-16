from common import bridge, check


def run():
    registry = {1: "SM4-CBC"}
    check(bridge.bridge_op017((registry[1]).encode("ascii")) == 1)
