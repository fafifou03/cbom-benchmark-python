from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    prefix = "X25519"
    suffix = "MLKEM768"
    selected = prefix + suffix
    check(bridge.bridge_group((selected).encode("ascii")) == 1)
