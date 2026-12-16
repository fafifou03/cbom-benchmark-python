from common import bridge, check


def run():
    prefix = "SERPE"
    suffix = "NT256"
    selected = prefix + suffix
    check(bridge.bridge_block((selected).encode("ascii")) == 1)
