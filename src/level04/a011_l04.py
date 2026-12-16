import hmac
from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    registry = {1: "sha256"}
    key = get_random_bytes(32)
    mac = hmac.new(key, message, registry[1]).digest()
    check(hmac.compare_digest(mac, hmac.new(key, message, registry[1]).digest()))
    check(not hmac.compare_digest(mac, hmac.new(key, changed, registry[1]).digest()))
