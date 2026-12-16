from common import bridge, check


def run():
    registry = {1: "ARIA-256-CBC"}
    check(bridge.bridge_op014((registry[1]).encode("ascii")) == 1)
