from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    check(bridge.bridge_sign(("ML-DSA-87").encode("ascii")) == 1)
