from common import bridge, check


def run():
    check(bridge.bridge_kem(("ML-KEM-768").encode("ascii")) == 1)
