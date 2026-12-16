import hashlib
from common import bridge, check, changed, get_random_bytes, message, reject
from level06.a026_l06_source import selected


def run():
    check(
        hashlib.new(selected, message).hexdigest() == "900150983cd24fb0d6963f7d28e17f72"
    )
