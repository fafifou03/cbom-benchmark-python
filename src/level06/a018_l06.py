from common import bridge, check

from level06.a018_l06_source import selected


def run():
    check(bridge.bridge_block((selected).encode("ascii")) == 1)
