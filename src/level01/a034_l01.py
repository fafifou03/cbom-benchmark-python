from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    check(bridge.bridge_sign(("SLH_DSA_PURE_SHA2_128S").encode("ascii")) == 1)
