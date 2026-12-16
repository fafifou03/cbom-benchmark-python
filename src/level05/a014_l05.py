from common import bridge, check


def apply(selected):
    check(bridge.bridge_op014((selected).encode("ascii")) == 1)


def run():
    apply("ARIA-256-CBC")
