from common import bridge, check


def run():
    selected = "HQC-128"
    check(bridge.bridge_kem((selected).encode("ascii")) == 1)
