from common import check, message
from Crypto.Hash import RIPEMD160


def run():
    check(
        (RIPEMD160).new(message).hexdigest()
        == "8eb208f7e05d987a9b044a8e98c6b087f15a0bfc"
    )
