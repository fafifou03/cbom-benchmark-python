from common import bridge, check


def run():
    prefix = "ML-D"
    suffix = "SA-44"
    selected = prefix + suffix
    check(bridge.bridge_sign((selected).encode("ascii")) == 1)
