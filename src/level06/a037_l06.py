from common import bridge, check

from level06.a037_l06_source import selected


def run():
    check(bridge.bridge_sign((selected).encode("ascii")) == 1)
