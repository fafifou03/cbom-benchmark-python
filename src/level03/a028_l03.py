from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    prefix = "ML-KE"
    suffix = "M-512"
    selected = prefix + suffix
    check(bridge.bridge_kem((selected).encode("ascii")) == 1)
