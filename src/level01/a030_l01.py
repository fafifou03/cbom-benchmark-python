from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    check(bridge.bridge_kem(("ML-KEM-1024").encode("ascii")) == 1)
