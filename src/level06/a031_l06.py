from common import bridge, check, changed, get_random_bytes, message, reject
from level06.a031_l06_source import selected


def run():
    check(bridge.bridge_sign((selected).encode("ascii")) == 1)
