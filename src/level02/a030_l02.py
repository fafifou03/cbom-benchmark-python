from common import bridge, check


def run():
    selected = "ML-KEM-1024"
    check(bridge.bridge_kem((selected).encode("ascii")) == 1)
