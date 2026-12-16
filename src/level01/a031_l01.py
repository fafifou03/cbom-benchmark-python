from common import bridge, check


def run():
    check(bridge.bridge_sign(("ML-DSA-44").encode("ascii")) == 1)
