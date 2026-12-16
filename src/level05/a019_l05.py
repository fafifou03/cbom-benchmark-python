from common import bridge, check, changed, get_random_bytes, message, reject


def apply(selected):
    check(bridge.bridge_block((selected).encode("ascii")) == 1)


def run():
    apply("SERPENT256")
