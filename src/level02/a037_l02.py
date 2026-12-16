from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    selected = "Falcon-512"
    check(bridge.bridge_sign((selected).encode("ascii")) == 1)
