from common import bridge, check


def run():
    check(bridge.bridge_op013(("CAMELLIA-256-CBC").encode("ascii")) == 1)
