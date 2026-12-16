from common import bridge, check


def run():
    check(bridge.bridge_op015(("SM2").encode("ascii")) == 1)
