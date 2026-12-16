from common import check, message
import hashlib


def dispatch(resolve):
    selected = resolve()
    check(
        hashlib.new(selected, message).hexdigest()
        == "a9993e364706816aba3e25717850c26c9cd0d89d"
    )


def run():
    dispatch(lambda: "sha1")
