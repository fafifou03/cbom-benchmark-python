from common import bridge, check


def run():
    prefix = "X25519"
    suffix = "MLKEM768"
    selected = prefix + suffix
    check(bridge.bridge_group((selected).encode("ascii")) == 1)
