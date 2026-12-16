from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    registry = {1: "WHIRLPOOL"}
    check(bridge.bridge_op022((registry[1]).encode("ascii")) == 1)
