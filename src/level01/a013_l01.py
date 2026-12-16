from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    check(bridge.bridge_op013(("CAMELLIA-256-CBC").encode("ascii")) == 1)
