from common import bridge, check


def run():
    check(bridge.bridge_kem(("ML-KEM-1024").encode("ascii")) == 1)
