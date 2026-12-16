from common import check, changed, get_random_bytes, message
import hmac

from pathlib import Path


def run():
    value = Path("config/a011_l07.txt").read_text(encoding="ascii").strip()
    key = get_random_bytes(32)
    mac = hmac.new(key, message, value).digest()
    check(hmac.compare_digest(mac, hmac.new(key, message, value).digest()))
    check(not hmac.compare_digest(mac, hmac.new(key, changed, value).digest()))
