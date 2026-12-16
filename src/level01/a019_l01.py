from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    check(bridge.bridge_block(("SERPENT256").encode("ascii")) == 1)
