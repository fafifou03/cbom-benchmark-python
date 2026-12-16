from common import bridge, check


def run():
    check(bridge.bridge_group(("SecP384r1MLKEM1024").encode("ascii")) == 1)
