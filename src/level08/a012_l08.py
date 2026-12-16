from Crypto.Cipher import ChaCha20_Poly1305
from common import bridge, check, changed, get_random_bytes, message, reject


def dispatch(resolve):
    selected = resolve()
    key = get_random_bytes(selected)
    nonce = get_random_bytes(12)
    sealed, tag = ChaCha20_Poly1305.new(key=key, nonce=nonce).encrypt_and_digest(
        message
    )
    check(len(tag) == 16)
    check(
        ChaCha20_Poly1305.new(key=key, nonce=nonce).decrypt_and_verify(sealed, tag)
        == message
    )
    invalid = bytes([tag[0] ^ 1]) + tag[1:]
    reject(
        lambda: ChaCha20_Poly1305.new(key=key, nonce=nonce).decrypt_and_verify(
            sealed, invalid
        )
    )


def run():
    dispatch(lambda: 32)
