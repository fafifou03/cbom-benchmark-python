from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    registry = {1: "SecP384r1MLKEM1024"}
    check(bridge.bridge_group((registry[1]).encode("ascii")) == 1)
