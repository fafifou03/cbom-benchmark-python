from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    registry = {1: "SM4-CBC"}
    check(bridge.bridge_op017((registry[1]).encode("ascii")) == 1)
