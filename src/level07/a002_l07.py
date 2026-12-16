from Crypto.Cipher import AES
from common import bridge, check, changed, get_random_bytes, message, reject
from pathlib import Path


def run():
    value = Path("config/a002_l07.txt").read_text(encoding="ascii").strip()
    key = get_random_bytes(int(value))
    nonce = get_random_bytes(12)
    sealed, tag = AES.new(
        key, AES.MODE_GCM, nonce=nonce, mac_len=16
    ).encrypt_and_digest(message)
    check(len(tag) == 16)
    check(
        AES.new(key, AES.MODE_GCM, nonce=nonce, mac_len=16).decrypt_and_verify(
            sealed, tag
        )
        == message
    )
    invalid = bytes([tag[0] ^ 1]) + tag[1:]
    reject(
        lambda: AES.new(key, AES.MODE_GCM, nonce=nonce, mac_len=16).decrypt_and_verify(
            sealed, invalid
        )
    )
