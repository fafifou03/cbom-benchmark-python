from common import bridge, check


def run():
    prefix = "S"
    suffix = "M2"
    selected = prefix + suffix
    check(bridge.bridge_op015((selected).encode("ascii")) == 1)
