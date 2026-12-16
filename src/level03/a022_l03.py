from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    prefix = "WHIR"
    suffix = "LPOOL"
    selected = prefix + suffix
    check(bridge.bridge_op022((selected).encode("ascii")) == 1)
