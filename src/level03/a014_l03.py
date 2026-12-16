from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    prefix = "ARIA-2"
    suffix = "56-CBC"
    selected = prefix + suffix
    check(bridge.bridge_op014((selected).encode("ascii")) == 1)
