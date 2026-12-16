from common import bridge, check


def run():
    selected = "SLH_DSA_PURE_SHA2_128S"
    check(bridge.bridge_sign((selected).encode("ascii")) == 1)
