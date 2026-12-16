from common import bridge, check


def run():
    selected = "ML-DSA-65"
    check(bridge.bridge_sign((selected).encode("ascii")) == 1)
