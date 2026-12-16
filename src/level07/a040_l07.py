from common import bridge, check, changed, get_random_bytes, message, reject
from pathlib import Path


def run():
    value = Path("config/a040_l07.txt").read_text(encoding="ascii").strip()
    check(bridge.bridge_group((value).encode("ascii")) == 1)
