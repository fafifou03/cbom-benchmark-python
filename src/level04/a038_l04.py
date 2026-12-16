from common import bridge, check


def run():
    registry = {1: "X25519MLKEM768"}
    check(bridge.bridge_group((registry[1]).encode("ascii")) == 1)
