from common import bridge, check


def apply(selected):
    check(bridge.bridge_sign((selected).encode("ascii")) == 1)


def run():
    apply("SLH_DSA_PURE_SHA2_128S")
