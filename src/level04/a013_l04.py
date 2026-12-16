from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    registry = {1: "CAMELLIA-256-CBC"}
    check(bridge.bridge_op013((registry[1]).encode("ascii")) == 1)
