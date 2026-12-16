from common import bridge, check

from level06.a016_l06_source import selected


def run():
    check(bridge.bridge_op016((selected).encode("ascii")) == 1)
