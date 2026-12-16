from common import bridge, check


def run():
    prefix = "ML-KE"
    suffix = "M-512"
    selected = prefix + suffix
    check(bridge.bridge_kem((selected).encode("ascii")) == 1)
