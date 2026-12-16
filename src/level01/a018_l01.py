from common import bridge, check


def run():
    check(bridge.bridge_block(("TWOFISH").encode("ascii")) == 1)
