from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    check(bridge.bridge_kem(("ML-KEM-512").encode("ascii")) == 1)
