from common import check, message
import hashlib


def dispatch(resolve):
    selected = resolve()
    check(
        hashlib.new(selected, message).hexdigest() == "900150983cd24fb0d6963f7d28e17f72"
    )


def run():
    dispatch(lambda: "md5")
