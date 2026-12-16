from common import bridge, check


def run():
    prefix = "ARIA-2"
    suffix = "56-CBC"
    selected = prefix + suffix
    check(bridge.bridge_op014((selected).encode("ascii")) == 1)
