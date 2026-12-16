from common import bridge, check


def run():
    prefix = "Falco"
    suffix = "n-512"
    selected = prefix + suffix
    check(bridge.bridge_sign((selected).encode("ascii")) == 1)
