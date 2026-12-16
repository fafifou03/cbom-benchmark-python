import hashlib
from common import bridge, check, changed, get_random_bytes, message, reject


def run():
    registry = {1: "md5"}
    check(
        hashlib.new(registry[1], message).hexdigest()
        == "900150983cd24fb0d6963f7d28e17f72"
    )
