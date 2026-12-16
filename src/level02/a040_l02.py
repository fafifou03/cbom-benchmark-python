from common import bridge, check


def run():
    selected = "SecP384r1MLKEM1024"
    check(bridge.bridge_group((selected).encode("ascii")) == 1)
