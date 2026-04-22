import hmac
import hashlib
import struct
import time
import base64
import urllib.request
import json

EMAIL     = "manusiele254@gmail.com"
GIST_URL  = "https://gist.github.com/manusiele/1bf4462f20e81f0dbb05ef4635c88b1a"


SUFFIX = "HENNGECHALLENGE004"

def generate_totp(secret: str) -> str:
    """RFC 6238 TOTP — HMAC-SHA-512, 10 digits, 30s step, T0=0."""
    key = secret.encode("ascii")
    t = int(time.time()) // 30
    msg = struct.pack(">Q", t)                          # 8-byte big-endian counter
    h = hmac.new(key, msg, hashlib.sha512).digest()
    offset = h[-1] & 0x0F
    code = struct.unpack(">I", h[offset:offset + 4])[0] & 0x7FFFFFFF
    return str(code % (10 ** 10)).zfill(10)             # 10-digit OTP

def submit():
    totp = generate_totp(EMAIL + SUFFIX)

    payload = json.dumps({
        "github_url":        GIST_URL,
        "contact_email":     EMAIL,
        "solution_language": "python"
    }).encode("utf-8")

    credentials = base64.b64encode(f"{EMAIL}:{totp}".encode()).decode()

    req = urllib.request.Request(
        url     = "https://api.challenge.hennge.com/challenges/backend-recursion/004",
        data    = payload,
        headers = {
            "Content-Type":  "application/json",
            "Authorization": f"Basic {credentials}",
        },
        method  = "POST",
    )

    print(f"TOTP       : {totp}")
    print(f"Credentials: {EMAIL}:<totp>")
    print(f"Gist URL   : {GIST_URL}")
    print(f"Submitting ...")

    try:
        with urllib.request.urlopen(req) as res:
            body = res.read().decode()
            print(f"\nStatus   : {res.status}")
            print(f"Response  : {body}")
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        print(f"\nStatus   : {e.code}")
        print(f"Response  : {body}")

if __name__ == "__main__":
    submit()
