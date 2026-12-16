#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <openssl/evp.h>
#include <openssl/rand.h>
#include <openssl/err.h>
#include <openssl/provider.h>
#include <openssl/rsa.h>
#include <openssl/ec.h>
#include <openssl/ssl.h>
#include <oqs/oqs.h>

#define REQUIRE(x)                                                                    \
    do {                                                                              \
        if (!(x)) {                                                                   \
            fprintf(stderr, "Validation failed at %s line %d\n", __FILE__, __LINE__); \
            ERR_print_errors_fp(stderr);                                              \
            abort();                                                                  \
        }                                                                             \
    } while (0)
static const unsigned char message[] = "abc";
static const unsigned char altered[] = "abd";

#include <gcrypt.h>
static void start(void) {
    REQUIRE(gcry_check_version(NULL));
    REQUIRE(OSSL_PROVIDER_load(NULL, "default"));
    REQUIRE(OSSL_PROVIDER_load(NULL, "legacy"));
}

static int open_box(EVP_CIPHER* method, const unsigned char* key, const unsigned char* iv,
                    const unsigned char* in, int length, unsigned char* tag) {
    EVP_CIPHER_CTX* ctx = EVP_CIPHER_CTX_new();
    unsigned char out[64];
    int n = 0, m = 0;
    REQUIRE(ctx && EVP_DecryptInit_ex2(ctx, method, key, iv, NULL));
    REQUIRE(EVP_DecryptUpdate(ctx, out, &n, in, length));
    if (tag) REQUIRE(EVP_CIPHER_CTX_ctrl(ctx, EVP_CTRL_AEAD_SET_TAG, 16, tag));
    int valid = EVP_DecryptFinal_ex(ctx, out + n, &m);
    EVP_CIPHER_CTX_free(ctx);
    return valid == 1 && n + m == 3 && memcmp(message, out, 3) == 0;
}

static int round_trip(EVP_CIPHER* method, int bytes, int iv_size, int authenticated) {
    unsigned char key[32], iv[16], out[64], tag[16];
    int n = 0, m = 0;
    EVP_CIPHER_CTX* ctx = EVP_CIPHER_CTX_new();
    REQUIRE(method && ctx && EVP_CIPHER_get_key_length(method) == bytes);
    REQUIRE(EVP_CIPHER_get_iv_length(method) == iv_size);
    REQUIRE(RAND_bytes(key, bytes) && (!iv_size || RAND_bytes(iv, iv_size)));
    REQUIRE(EVP_EncryptInit_ex2(ctx, method, key, iv_size ? iv : NULL, NULL));
    REQUIRE(EVP_EncryptUpdate(ctx, out, &n, message, 3));
    REQUIRE(EVP_EncryptFinal_ex(ctx, out + n, &m));
    if (authenticated) REQUIRE(EVP_CIPHER_CTX_ctrl(ctx, EVP_CTRL_AEAD_GET_TAG, 16, tag));
    REQUIRE(open_box(method, key, iv, out, n + m, authenticated ? tag : NULL));
    if (authenticated) {
        tag[0] ^= 1;
        REQUIRE(!open_box(method, key, iv, out, n + m, tag));
    }
    EVP_CIPHER_CTX_free(ctx);
    EVP_CIPHER_free(method);
    return 1;
}

#include <gcrypt.h>
static int blocks(int id) {
    unsigned char key[32], iv[16], buf[16];
    unsigned char clear[16] = {'a', 'b', 'c'};
    memset(clear + 3, 13, 13);
    REQUIRE(id && gcry_check_version(NULL) && RAND_bytes(key, 32) && RAND_bytes(iv, 16));
    gcry_cipher_hd_t h;
    REQUIRE(!gcry_cipher_open(&h, id, GCRY_CIPHER_MODE_CBC, 0));
    REQUIRE(!gcry_cipher_setkey(h, key, sizeof key));
    REQUIRE(!gcry_cipher_setiv(h, iv, sizeof iv));
    REQUIRE(!gcry_cipher_encrypt(h, buf, sizeof buf, clear, sizeof clear));
    REQUIRE(!gcry_cipher_reset(h) && !gcry_cipher_setiv(h, iv, sizeof iv));
    REQUIRE(!gcry_cipher_decrypt(h, buf, sizeof buf, NULL, 0));
    REQUIRE(!memcmp(buf, clear, sizeof clear));
    gcry_cipher_close(h);
    return 1;
}

static int digest_vector(EVP_MD* md, const char* expected) {
    unsigned char out[EVP_MAX_MD_SIZE];
    unsigned int length = 0;
    REQUIRE(md && EVP_Digest(message, 3, out, &length, md, NULL));
    REQUIRE(strlen(expected) == 2 * length);
    char hex[2 * EVP_MAX_MD_SIZE + 1];
    for (unsigned i = 0; i < length; ++i) snprintf(hex + 2 * i, 3, "%02x", out[i]);
    REQUIRE(!strcmp(hex, expected));
    EVP_MD_free(md);
    return 1;
}

static void signing_options(EVP_PKEY_CTX* ctx, int pss, int identity) {
    (void)pss;
    if (identity) REQUIRE(EVP_PKEY_CTX_set1_id(ctx, "1234567812345678", 16) > 0);
}
static int signature(EVP_PKEY* key, const char* hash, int pss, int identity) {
    REQUIRE(key && (!pss || EVP_PKEY_get_bits(key) == 4096));
    unsigned char sig[1024];
    size_t n = sizeof sig;
    EVP_PKEY_CTX* ctx = NULL;
    EVP_MD_CTX* m = EVP_MD_CTX_new();
    REQUIRE(m && EVP_DigestSignInit_ex(m, &ctx, hash, NULL, NULL, key, NULL));
    signing_options(ctx, pss, identity);
    REQUIRE(EVP_DigestSign(m, sig, &n, message, 3));
    EVP_MD_CTX_free(m);
    for (int i = 0; i < 2; ++i) {
        m = EVP_MD_CTX_new();
        REQUIRE(m && EVP_DigestVerifyInit_ex(m, &ctx, hash, NULL, NULL, key, NULL));
        signing_options(ctx, pss, identity);
        REQUIRE(EVP_DigestVerify(m, sig, n, i ? altered : message, 3) == 1 - i);
        EVP_MD_CTX_free(m);
    }
    EVP_PKEY_free(key);
    return 1;
}

static int encapsulation(OQS_KEM* k) {
    REQUIRE(k);
    unsigned char* pk = (unsigned char*)OQS_MEM_malloc(k->length_public_key);
    unsigned char* sk = (unsigned char*)OQS_MEM_malloc(k->length_secret_key);
    unsigned char* ct = (unsigned char*)OQS_MEM_malloc(k->length_ciphertext);
    unsigned char* s = (unsigned char*)OQS_MEM_malloc(2 * k->length_shared_secret);
    REQUIRE(pk && sk && ct && s && k->length_shared_secret);
    REQUIRE(OQS_KEM_keypair(k, pk, sk) == OQS_SUCCESS);
    REQUIRE(OQS_KEM_encaps(k, ct, s, pk) == OQS_SUCCESS);
    REQUIRE(OQS_KEM_decaps(k, s + k->length_shared_secret, ct, sk) == OQS_SUCCESS);
    REQUIRE(!CRYPTO_memcmp(s, s + k->length_shared_secret, k->length_shared_secret));
    OQS_MEM_secure_free(sk, k->length_secret_key);
    OQS_MEM_secure_free(s, 2 * k->length_shared_secret);
    OQS_MEM_insecure_free(ct);
    OQS_MEM_insecure_free(pk);
    OQS_KEM_free(k);
    return 1;
}

static int sign_and_verify(OQS_SIG* s) {
    REQUIRE(s);
    unsigned char* pk = (unsigned char*)OQS_MEM_malloc(s->length_public_key);
    unsigned char* sk = (unsigned char*)OQS_MEM_malloc(s->length_secret_key);
    unsigned char* sig = (unsigned char*)OQS_MEM_malloc(s->length_signature);
    size_t len = 0;
    REQUIRE(pk && sk && sig && OQS_SIG_keypair(s, pk, sk) == OQS_SUCCESS);
    REQUIRE(OQS_SIG_sign(s, sig, &len, message, 3, sk) == OQS_SUCCESS);
    REQUIRE(len && OQS_SIG_verify(s, message, 3, sig, len, pk) == OQS_SUCCESS);
    REQUIRE(OQS_SIG_verify(s, altered, 3, sig, len, pk) != OQS_SUCCESS);
    OQS_MEM_secure_free(sk, s->length_secret_key);
    OQS_MEM_insecure_free(sig);
    OQS_MEM_insecure_free(pk);
    OQS_SIG_free(s);
    return 1;
}

static void advance(SSL* peer) {
    if (SSL_is_init_finished(peer)) return;
    int r = SSL_do_handshake(peer);
    if (r != 1) {
        int why = SSL_get_error(peer, r);
        REQUIRE(why == SSL_ERROR_WANT_READ || why == SSL_ERROR_WANT_WRITE);
    }
}
static int negotiate(const char* group) {
    SSL_CTX* ctx = SSL_CTX_new(TLS_method());
    REQUIRE(ctx && SSL_CTX_set_min_proto_version(ctx, TLS1_3_VERSION));
    REQUIRE(SSL_CTX_set_max_proto_version(ctx, TLS1_3_VERSION));
    REQUIRE(SSL_CTX_set_ciphersuites(ctx, "TLS_AES_128_GCM_SHA256"));
    REQUIRE(SSL_CTX_set1_groups_list(ctx, group));
    EVP_PKEY* key = EVP_PKEY_Q_keygen(NULL, NULL, "ED25519");
    X509* cert = X509_new();
    REQUIRE(key && cert && X509_set_version(cert, 2));
    REQUIRE(ASN1_INTEGER_set(X509_get_serialNumber(cert), 1));
    REQUIRE(X509_gmtime_adj(X509_getm_notBefore(cert), -60));
    REQUIRE(X509_gmtime_adj(X509_getm_notAfter(cert), 3600));
    X509_NAME* subject = X509_get_subject_name(cert);
    REQUIRE(X509_NAME_add_entry_by_txt(subject, "CN", MBSTRING_ASC,
                                       (const unsigned char*)"localhost", -1, -1, 0));
    REQUIRE(X509_set_issuer_name(cert, subject) && X509_set_pubkey(cert, key));
    REQUIRE(X509_sign(cert, key, NULL) > 0);
    REQUIRE(SSL_CTX_use_certificate(ctx, cert) && SSL_CTX_use_PrivateKey(ctx, key));
    REQUIRE(X509_STORE_add_cert(SSL_CTX_get_cert_store(ctx), cert));
    SSL *a = SSL_new(ctx), *b = SSL_new(ctx);
    BIO *x = NULL, *y = NULL;
    REQUIRE(a && b && BIO_new_bio_pair(&x, 0, &y, 0));
    SSL_set_bio(a, x, x);
    SSL_set_bio(b, y, y);
    SSL_set_connect_state(a);
    SSL_set_accept_state(b);
    SSL_set_verify(a, SSL_VERIFY_PEER, NULL);
    REQUIRE(SSL_set1_host(a, "localhost"));
    for (int i = 0; i < 32 && !(SSL_is_init_finished(a) && SSL_is_init_finished(b)); ++i) {
        advance(a);
        advance(b);
    }
    REQUIRE(SSL_is_init_finished(a) && SSL_is_init_finished(b));
    REQUIRE(SSL_get_verify_result(a) == X509_V_OK && SSL_version(a) == TLS1_3_VERSION);
    REQUIRE(SSL_get0_group_name(a) && !strcmp(SSL_get0_group_name(a), group));
    REQUIRE(SSL_get0_group_name(b) && !strcmp(SSL_get0_group_name(b), group));
    REQUIRE(!strcmp(SSL_get_cipher_name(a), "TLS_AES_128_GCM_SHA256"));
    unsigned char got[3];
    REQUIRE(SSL_write(a, message, 3) == 3 && SSL_read(b, got, sizeof got) == 3);
    REQUIRE(!memcmp(got, message, 3));
    SSL_free(a);
    SSL_free(b);
    X509_free(cert);
    EVP_PKEY_free(key);
    SSL_CTX_free(ctx);
    return 1;
}

void bridge_start(void) {
    start();
}

int bridge_op013(const char* selected) {
    return round_trip(EVP_CIPHER_fetch(NULL, selected, NULL), 32, 16, 0);
}

int bridge_op014(const char* selected) {
    return round_trip(EVP_CIPHER_fetch(NULL, selected, NULL), 32, 16, 0);
}

int bridge_op015(const char* selected) {
    return signature(EVP_PKEY_Q_keygen(NULL, NULL, selected), "SM3", 0, 1);
}

int bridge_op016(const char* selected) {
    return digest_vector(EVP_MD_fetch(NULL, selected, NULL),
                         "66c7f0f462eeedd9d1f2d46bdc10e4e24167c4875cf2f7a2297da02b8f4ba8e0");
}

int bridge_op017(const char* selected) {
    return round_trip(EVP_CIPHER_fetch(NULL, selected, NULL), 16, 16, 0);
}

int bridge_block(const char* selected) {
    return blocks(gcry_cipher_map_name(selected));
}

int bridge_op022(const char* selected) {
    return digest_vector(EVP_MD_fetch(NULL, selected, NULL),
                         "4e2448a4c6f486bb16b6562c73b4020bf3043e3a731bce721ae1b303d97e6d4c7181eebdb"
                         "6c57e277d0e34957114cbd6c797fc9d95d8b582d225292076d4eef5");
}

int bridge_kem(const char* selected) {
    return encapsulation(OQS_KEM_new(selected));
}

int bridge_sign(const char* selected) {
    return sign_and_verify(OQS_SIG_new(selected));
}

int bridge_group(const char* selected) {
    return negotiate(selected);
}
