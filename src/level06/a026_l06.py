from common import check, message
import hashlib

from level06.a026_l06_source import selected


def run():
    check(
        hashlib.new(selected, message).hexdigest() == "900150983cd24fb0d6963f7d28e17f72"
    )
