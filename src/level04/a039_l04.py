from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    registry = {1: "SecP256r1MLKEM768"}
    check(bridge.bridge_group((registry[1]).encode("ascii")) == 1)
