from common import check, message
import hashlib


def run():
    check(hashlib.new("md5", message).hexdigest() == "900150983cd24fb0d6963f7d28e17f72")
