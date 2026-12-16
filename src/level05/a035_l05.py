from common import bridge, check


def apply(selected):
    check(bridge.bridge_kem((selected).encode("ascii")) == 1)


def run():
    apply("FrodoKEM-640-AES")
