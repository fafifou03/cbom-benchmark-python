from common import bridge, check


def run():
    check(bridge.bridge_op014(("ARIA-256-CBC").encode("ascii")) == 1)
