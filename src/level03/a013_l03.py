from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    prefix = "CAMELLIA"
    suffix = "-256-CBC"
    selected = prefix + suffix
    check(bridge.bridge_op013((selected).encode("ascii")) == 1)
