from common import bridge, check


def run():
    selected = "SM4-CBC"
    check(bridge.bridge_op017((selected).encode("ascii")) == 1)
