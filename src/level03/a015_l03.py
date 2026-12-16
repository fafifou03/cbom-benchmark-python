from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    prefix = "S"
    suffix = "M2"
    selected = prefix + suffix
    check(bridge.bridge_op015((selected).encode("ascii")) == 1)
