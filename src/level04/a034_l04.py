from common import bridge, check


def run():
    registry = {1: "SLH_DSA_PURE_SHA2_128S"}
    check(bridge.bridge_sign((registry[1]).encode("ascii")) == 1)
