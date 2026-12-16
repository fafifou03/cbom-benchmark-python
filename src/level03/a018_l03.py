from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    prefix = "TWO"
    suffix = "FISH"
    selected = prefix + suffix
    check(bridge.bridge_block((selected).encode("ascii")) == 1)
