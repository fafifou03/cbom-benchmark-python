from Crypto.Hash import RIPEMD160
from common import bridge, check, changed, get_random_bytes, message, reject
from level06.a020_l06_source import selected


def run():
    check(
        (selected).new(message).hexdigest()
        == "8eb208f7e05d987a9b044a8e98c6b087f15a0bfc"
    )
