from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    check(bridge.bridge_op017(("SM4-CBC").encode("ascii")) == 1)
