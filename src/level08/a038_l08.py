from common import bridge, check, changed, get_random_bytes, message, reject


def dispatch(resolve):
    selected = resolve()
    check(bridge.bridge_group((selected).encode("ascii")) == 1)


def run():
    dispatch(lambda: "X25519MLKEM768")
