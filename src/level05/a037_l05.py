from common import bridge, check


def apply(selected):
    check(bridge.bridge_sign((selected).encode("ascii")) == 1)


def run():
    apply("Falcon-512")
