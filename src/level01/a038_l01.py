from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    check(bridge.bridge_group(("X25519MLKEM768").encode("ascii")) == 1)
