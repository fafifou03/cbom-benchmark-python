from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    selected = "SM3"
    check(bridge.bridge_op016((selected).encode("ascii")) == 1)
