from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    check(bridge.bridge_group(("SecP384r1MLKEM1024").encode("ascii")) == 1)
