from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    prefix = "SM4"
    suffix = "-CBC"
    selected = prefix + suffix
    check(bridge.bridge_op017((selected).encode("ascii")) == 1)
