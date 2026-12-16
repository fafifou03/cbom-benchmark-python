from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    prefix = "HQC"
    suffix = "-128"
    selected = prefix + suffix
    check(bridge.bridge_kem((selected).encode("ascii")) == 1)
