from common import bridge, check, changed, get_random_bytes, message, reject


def dispatch(resolve):
    selected = resolve()
    check(bridge.bridge_sign((selected).encode("ascii")) == 1)


def run():
    dispatch(lambda: "SLH_DSA_PURE_SHA2_128S")
