from common import bridge, check, changed, get_random_bytes, message, reject


def apply(selected):
    check(bridge.bridge_op017((selected).encode("ascii")) == 1)


def run():
    apply("SM4-CBC")
