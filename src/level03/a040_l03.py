from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    prefix = "SecP384r1"
    suffix = "MLKEM1024"
    selected = prefix + suffix
    check(bridge.bridge_group((selected).encode("ascii")) == 1)
