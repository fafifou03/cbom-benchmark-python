from common import bridge, check


def run():
    selected = "SecP256r1MLKEM768"
    check(bridge.bridge_group((selected).encode("ascii")) == 1)
