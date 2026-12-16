from common import bridge, check


def run():
    check(bridge.bridge_op022(("WHIRLPOOL").encode("ascii")) == 1)
