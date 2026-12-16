from common import bridge, check


def run():
    prefix = "S"
    suffix = "M3"
    selected = prefix + suffix
    check(bridge.bridge_op016((selected).encode("ascii")) == 1)
