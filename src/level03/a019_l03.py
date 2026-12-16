from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    prefix = "SERPE"
    suffix = "NT256"
    selected = prefix + suffix
    check(bridge.bridge_block((selected).encode("ascii")) == 1)
