from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    selected = "TWOFISH"
    check(bridge.bridge_block((selected).encode("ascii")) == 1)
