from common import bridge, check, changed, get_random_bytes, message, reject
from level06.a015_l06_source import selected


def run():
    check(bridge.bridge_op015((selected).encode("ascii")) == 1)
