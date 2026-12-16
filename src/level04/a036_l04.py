from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    registry = {1: "HQC-128"}
    check(bridge.bridge_kem((registry[1]).encode("ascii")) == 1)
