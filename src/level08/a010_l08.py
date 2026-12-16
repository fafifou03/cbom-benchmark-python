import hashlib
from common import bridge, check, changed, get_random_bytes, message, reject


def dispatch(resolve):
    selected = resolve()
    check(
        hashlib.new(selected, message).hexdigest()
        == "ddaf35a193617abacc417349ae20413112e6fa4e89a97ea20a9eeee64b55d39a2192992a274fc1a836ba3c23a3feebbd454d4423643ce80e2a9ac94fa54ca49f"
    )


def run():
    dispatch(lambda: "sha512")
