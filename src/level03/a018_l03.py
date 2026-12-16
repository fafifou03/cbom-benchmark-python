from common import bridge, check


def run():
    prefix = "TWO"
    suffix = "FISH"
    selected = prefix + suffix
    check(bridge.bridge_block((selected).encode("ascii")) == 1)
