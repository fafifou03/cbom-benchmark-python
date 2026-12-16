from common import bridge, check


def run():
    prefix = "WHIR"
    suffix = "LPOOL"
    selected = prefix + suffix
    check(bridge.bridge_op022((selected).encode("ascii")) == 1)
