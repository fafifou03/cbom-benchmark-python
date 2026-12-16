from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    registry = {1: "SERPENT256"}
    check(bridge.bridge_block((registry[1]).encode("ascii")) == 1)
