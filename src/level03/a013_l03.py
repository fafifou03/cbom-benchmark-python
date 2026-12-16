from common import bridge, check


def run():
    prefix = "CAMELLIA"
    suffix = "-256-CBC"
    selected = prefix + suffix
    check(bridge.bridge_op013((selected).encode("ascii")) == 1)
