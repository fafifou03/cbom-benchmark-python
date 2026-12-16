from common import bridge, check


def run():
    check(bridge.bridge_op017(("SM4-CBC").encode("ascii")) == 1)
