from common import bridge, check


def run():
    check(bridge.bridge_group(("X25519MLKEM768").encode("ascii")) == 1)
