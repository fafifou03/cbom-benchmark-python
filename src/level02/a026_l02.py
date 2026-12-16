from common import check, message
import hashlib


def run():
    selected = "md5"
    check(
        hashlib.new(selected, message).hexdigest() == "900150983cd24fb0d6963f7d28e17f72"
    )
