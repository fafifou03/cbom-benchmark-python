from common import bridge, check


def run():
    prefix = "SM4"
    suffix = "-CBC"
    selected = prefix + suffix
    check(bridge.bridge_op017((selected).encode("ascii")) == 1)
