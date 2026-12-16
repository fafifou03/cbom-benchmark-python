from common import bridge, check


def run():
    check(bridge.bridge_sign(("Falcon-512").encode("ascii")) == 1)
