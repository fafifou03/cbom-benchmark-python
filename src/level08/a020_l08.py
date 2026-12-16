from common import check, message
from Crypto.Hash import RIPEMD160


def dispatch(resolve):
    selected = resolve()
    check(
        (selected).new(message).hexdigest()
        == "8eb208f7e05d987a9b044a8e98c6b087f15a0bfc"
    )


def run():
    dispatch(lambda: RIPEMD160)
