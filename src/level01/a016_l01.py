from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    check(bridge.bridge_op016(("SM3").encode("ascii")) == 1)
