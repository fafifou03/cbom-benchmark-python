from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    selected = "SM2"
    check(bridge.bridge_op015((selected).encode("ascii")) == 1)
