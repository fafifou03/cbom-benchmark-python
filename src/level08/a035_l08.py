from common import bridge, check, changed, get_random_bytes, message, reject


def dispatch(resolve):
    selected = resolve()
    check(bridge.bridge_kem((selected).encode("ascii")) == 1)


def run():
    dispatch(lambda: "FrodoKEM-640-AES")
