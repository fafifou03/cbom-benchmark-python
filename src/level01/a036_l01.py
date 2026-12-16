from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    check(bridge.bridge_kem(("HQC-128").encode("ascii")) == 1)
