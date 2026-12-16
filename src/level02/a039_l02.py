from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    selected = "SecP256r1MLKEM768"
    check(bridge.bridge_group((selected).encode("ascii")) == 1)
