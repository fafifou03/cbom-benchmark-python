from common import bridge, check

from pathlib import Path


def run():
    value = Path("config/a022_l07.txt").read_text(encoding="ascii").strip()
    check(bridge.bridge_op022((value).encode("ascii")) == 1)
