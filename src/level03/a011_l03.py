import hmac
from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    prefix = "sha"
    suffix = "256"
    selected = prefix + suffix
    key = get_random_bytes(32)
    mac = hmac.new(key, message, selected).digest()
    check(hmac.compare_digest(mac, hmac.new(key, message, selected).digest()))
    check(not hmac.compare_digest(mac, hmac.new(key, changed, selected).digest()))
