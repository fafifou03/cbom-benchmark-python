from common import bridge, check


def run():
    check(bridge.bridge_op016(("SM3").encode("ascii")) == 1)
