from common import bridge, check


def run():
    prefix = "HQC"
    suffix = "-128"
    selected = prefix + suffix
    check(bridge.bridge_kem((selected).encode("ascii")) == 1)
