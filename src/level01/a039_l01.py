from common import bridge, check


def run():
    check(bridge.bridge_group(("SecP256r1MLKEM768").encode("ascii")) == 1)
