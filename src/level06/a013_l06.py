from common import bridge, check, changed, get_random_bytes, message, reject
from level06.a013_l06_source import selected


def run():
    check(bridge.bridge_op013((selected).encode("ascii")) == 1)
