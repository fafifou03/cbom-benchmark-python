from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    selected = "SLH_DSA_PURE_SHA2_128S"
    check(bridge.bridge_sign((selected).encode("ascii")) == 1)
