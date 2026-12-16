from common import bridge, check


def run():
    check(bridge.bridge_block(("SERPENT256").encode("ascii")) == 1)
