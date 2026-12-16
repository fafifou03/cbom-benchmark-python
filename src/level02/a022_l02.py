from common import bridge, check


def run():
    selected = "WHIRLPOOL"
    check(bridge.bridge_op022((selected).encode("ascii")) == 1)
