import hashlib
from common import bridge, check, changed, get_random_bytes, message, reject


def dispatch(resolve):
    selected = resolve()
    check(
        hashlib.new(selected, message).hexdigest() == "900150983cd24fb0d6963f7d28e17f72"
    )


def run():
    dispatch(lambda: "md5")
