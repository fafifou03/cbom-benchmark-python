from common import bridge, check, changed, get_random_bytes, message, reject


def apply(selected):
    check(bridge.bridge_kem((selected).encode("ascii")) == 1)


def run():
    apply("FrodoKEM-640-AES")
