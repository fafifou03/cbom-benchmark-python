from common import bridge, check


def run():
    prefix = "SLH_DSA_PUR"
    suffix = "E_SHA2_128S"
    selected = prefix + suffix
    check(bridge.bridge_sign((selected).encode("ascii")) == 1)
