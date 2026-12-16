from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    check(bridge.bridge_group(("SecP256r1MLKEM768").encode("ascii")) == 1)
