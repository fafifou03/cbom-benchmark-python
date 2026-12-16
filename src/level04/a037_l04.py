from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    registry = {1: "Falcon-512"}
    check(bridge.bridge_sign((registry[1]).encode("ascii")) == 1)
