from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    selected = "ARIA-256-CBC"
    check(bridge.bridge_op014((selected).encode("ascii")) == 1)
