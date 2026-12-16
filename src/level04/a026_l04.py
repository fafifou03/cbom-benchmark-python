from common import check, message
import hashlib


def run():
    registry = {1: "md5"}
    check(
        hashlib.new(registry[1], message).hexdigest()
        == "900150983cd24fb0d6963f7d28e17f72"
    )
