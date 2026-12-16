import hashlib
from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    prefix = "bla"
    suffix = "ke2b"
    selected = prefix + suffix
    check(
        hashlib.new(selected, message).hexdigest()
        == "ba80a53f981c4d0d6a2797b69f12f6e94c212f14685ac4b74b12bb6fdbffa2d17d87c5392aab792dc252d5de4533cc9518d38aa8dbf1925ab92386edd4009923"
    )
