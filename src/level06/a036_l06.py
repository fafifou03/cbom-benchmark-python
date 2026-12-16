from common import bridge, check, changed, get_random_bytes, message, reject
from level06.a036_l06_source import selected


def run():
    check(bridge.bridge_kem((selected).encode("ascii")) == 1)
