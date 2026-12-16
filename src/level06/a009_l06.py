import hashlib
from common import bridge, check, changed, get_random_bytes, message, reject
from level06.a009_l06_source import selected


def run():
    check(
        hashlib.new(selected, message).hexdigest()
        == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    )
