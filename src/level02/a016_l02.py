from common import bridge, check


def run():
    selected = "SM3"
    check(bridge.bridge_op016((selected).encode("ascii")) == 1)
