from common import bridge, check

from level06.a017_l06_source import selected


def run():
    check(bridge.bridge_op017((selected).encode("ascii")) == 1)
