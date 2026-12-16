from common import bridge, check


def run():
    prefix = "ML-KE"
    suffix = "M-1024"
    selected = prefix + suffix
    check(bridge.bridge_kem((selected).encode("ascii")) == 1)
