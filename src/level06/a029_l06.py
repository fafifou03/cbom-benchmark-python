from common import bridge, check

from level06.a029_l06_source import selected


def run():
    check(bridge.bridge_kem((selected).encode("ascii")) == 1)
