import hashlib
from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    prefix = "sh"
    suffix = "a1"
    selected = prefix + suffix
    check(
        hashlib.new(selected, message).hexdigest()
        == "a9993e364706816aba3e25717850c26c9cd0d89d"
    )
