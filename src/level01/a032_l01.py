from common import bridge, check


def run():
    check(bridge.bridge_sign(("ML-DSA-65").encode("ascii")) == 1)
