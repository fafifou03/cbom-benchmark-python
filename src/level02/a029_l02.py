from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    selected = "ML-KEM-768"
    check(bridge.bridge_kem((selected).encode("ascii")) == 1)
