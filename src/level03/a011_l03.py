from common import check, changed, get_random_bytes, message
import hmac


def run():
    prefix = "sha"
    suffix = "256"
    selected = prefix + suffix
    key = get_random_bytes(32)
    mac = hmac.new(key, message, selected).digest()
    check(hmac.compare_digest(mac, hmac.new(key, message, selected).digest()))
    check(not hmac.compare_digest(mac, hmac.new(key, changed, selected).digest()))
