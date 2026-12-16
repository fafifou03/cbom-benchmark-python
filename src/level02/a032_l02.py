from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    selected = "ML-DSA-65"
    check(bridge.bridge_sign((selected).encode("ascii")) == 1)
