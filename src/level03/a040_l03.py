from common import bridge, check


def run():
    prefix = "SecP384r1"
    suffix = "MLKEM1024"
    selected = prefix + suffix
    check(bridge.bridge_group((selected).encode("ascii")) == 1)
