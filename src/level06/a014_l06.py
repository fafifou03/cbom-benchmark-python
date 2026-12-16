from common import bridge, check

from level06.a014_l06_source import selected


def run():
    check(bridge.bridge_op014((selected).encode("ascii")) == 1)
