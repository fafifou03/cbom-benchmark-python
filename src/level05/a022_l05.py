from common import bridge, check


def apply(selected):
    check(bridge.bridge_op022((selected).encode("ascii")) == 1)


def run():
    apply("WHIRLPOOL")
