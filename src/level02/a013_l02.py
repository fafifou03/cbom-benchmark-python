from common import bridge, check


def run():
    selected = "CAMELLIA-256-CBC"
    check(bridge.bridge_op013((selected).encode("ascii")) == 1)
