from common import check, message


def run():
    from importlib import import_module

    family = "RIPEMD"
    selected = import_module("Crypto.Hash." + family + str(160))
    check(
        (selected).new(message).hexdigest()
        == "8eb208f7e05d987a9b044a8e98c6b087f15a0bfc"
    )
