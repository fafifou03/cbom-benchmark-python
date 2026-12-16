from common import bridge, check


def run():
    selected = "ARIA-256-CBC"
    check(bridge.bridge_op014((selected).encode("ascii")) == 1)
