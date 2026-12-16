import hashlib
from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    check(
        hashlib.new("sha1", message).hexdigest()
        == "a9993e364706816aba3e25717850c26c9cd0d89d"
    )
