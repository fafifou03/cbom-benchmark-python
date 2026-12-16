from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    selected = "SM4-CBC"
    check(bridge.bridge_op017((selected).encode("ascii")) == 1)
