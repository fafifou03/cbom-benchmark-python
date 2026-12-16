from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    selected = "X25519MLKEM768"
    check(bridge.bridge_group((selected).encode("ascii")) == 1)
