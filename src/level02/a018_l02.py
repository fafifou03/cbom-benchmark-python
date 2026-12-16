from common import bridge, check


def run():
    selected = "TWOFISH"
    check(bridge.bridge_block((selected).encode("ascii")) == 1)
