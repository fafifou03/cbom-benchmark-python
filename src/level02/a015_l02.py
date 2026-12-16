from common import bridge, check


def run():
    selected = "SM2"
    check(bridge.bridge_op015((selected).encode("ascii")) == 1)
