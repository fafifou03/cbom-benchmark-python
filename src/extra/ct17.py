from common import check, message
import hashlib
import os


def run():
    if os.getenv("CT17_WIDE") == "1":
        check(
            hashlib.new("sha512", message).hexdigest()
            == "ddaf35a193617abacc417349ae20413112e6fa4e89a97ea20a9eeee64b55d39a2192992a274fc1a836ba3c23a3feebbd454d4423643ce80e2a9ac94fa54ca49f"
        )
    else:
        check(
            hashlib.new("sha256", message).hexdigest()
            == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
        )
