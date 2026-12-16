from common import check, message
import hashlib
from pathlib import Path


def run():
    check(
        hashlib.new(Path("config/ct14.txt").read_text().strip(), message).hexdigest()
        == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    )
