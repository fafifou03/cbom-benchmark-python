from common import bridge, check


def run():
    selected = "Falcon-512"
    check(bridge.bridge_sign((selected).encode("ascii")) == 1)
