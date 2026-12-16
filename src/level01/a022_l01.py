from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    check(bridge.bridge_op022(("WHIRLPOOL").encode("ascii")) == 1)
