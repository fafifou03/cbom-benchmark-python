from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    selected = "SERPENT256"
    check(bridge.bridge_block((selected).encode("ascii")) == 1)
