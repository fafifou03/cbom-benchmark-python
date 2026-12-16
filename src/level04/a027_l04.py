from common import check, message
import hashlib


def run():
    registry = {1: "sha1"}
    check(
        hashlib.new(registry[1], message).hexdigest()
        == "a9993e364706816aba3e25717850c26c9cd0d89d"
    )
