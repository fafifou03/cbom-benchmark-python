from common import bridge, check


def run():
    selected = "X25519MLKEM768"
    check(bridge.bridge_group((selected).encode("ascii")) == 1)
