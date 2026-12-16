from common import bridge, check


def run():
    check(bridge.bridge_sign(("SLH_DSA_PURE_SHA2_128S").encode("ascii")) == 1)
