from common import bridge, check, changed, get_random_bytes, message, reject


def dispatch(resolve):
    selected = resolve()
    check(bridge.bridge_op015((selected).encode("ascii")) == 1)


def run():
    dispatch(lambda: "SM2")
