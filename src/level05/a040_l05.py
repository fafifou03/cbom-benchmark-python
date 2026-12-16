from common import bridge, check


def apply(selected):
    check(bridge.bridge_group((selected).encode("ascii")) == 1)


def run():
    apply("SecP384r1MLKEM1024")
