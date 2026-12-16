from common import bridge, check


def apply(selected):
    check(bridge.bridge_block((selected).encode("ascii")) == 1)


def run():
    apply("SERPENT256")
