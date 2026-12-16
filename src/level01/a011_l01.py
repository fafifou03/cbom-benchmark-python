from common import check, changed, get_random_bytes, message
import hmac


def run():
    key = get_random_bytes(32)
    mac = hmac.new(key, message, "sha256").digest()
    check(hmac.compare_digest(mac, hmac.new(key, message, "sha256").digest()))
    check(not hmac.compare_digest(mac, hmac.new(key, changed, "sha256").digest()))
