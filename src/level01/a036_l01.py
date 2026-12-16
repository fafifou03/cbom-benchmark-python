from common import bridge, check


def run():
    check(bridge.bridge_kem(("HQC-128").encode("ascii")) == 1)
