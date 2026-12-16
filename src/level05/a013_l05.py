from common import bridge, check


def apply(selected):
    check(bridge.bridge_op013((selected).encode("ascii")) == 1)


def run():
    apply("CAMELLIA-256-CBC")
