"""Rebuild the missing Phase 3.2 final-AES candidate audit.

The terminal OpenSSL blob is copied verbatim from the original phase3-assets text.
This script enumerates only clue-grounded password/material variants, tries the
four KDF/key forms documented by experiment 104, and exact-gates any recovered
32-byte scalar against the two prize targets. It never prints private material
unless an exact target match is found.
"""
from __future__ import annotations

import base64
import hashlib
import itertools
import json
import re
from pathlib import Path

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from coincurve import PrivateKey

N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
TARGETS = {
    "prize-main": bytes.fromhex("a9553269572a317e39f0f518cb87c1a0ee1dbae4"),
    "prize-halving": bytes.fromhex("4bc468447fe1b048ad030a2f9a125478eabc4ed6"),
}

def hash160(data: bytes) -> bytes:
    return hashlib.new("ripemd160", hashlib.sha256(data).digest()).digest()

BLOB_B64 = (
    "U2FsdGVkX1+0Wl49gnWTyiimluu7V3+vl7st0gUt9sWDzNLxDmlPMsDSiuW2a46z"
    "gKlIi8aaqY5gpJPPEzW1n9n3/26qs4zstWtPKF8Zs/BTNN4IiEh4qu18mdC0NAv4"
)
CARRIED_CODE = bytes.fromhex(
    "250f37726d6862939f723edc4f993fde9d33c6004aab4f2203d9ee489d61ce4c"
)
TOKENS = [
    "matrixsumlist", "enter", "lastwordsbeforearchichoice",
    "thispassword", "matrixsumlist", "yourlastcommand", "secondanswer",
]
PHRASES = [
    "One for one, four for one.",
    "HALF", "BETTER HALF", "BETTERHALF", "HALFANDBETTERHALF",
    "the half and better half", "half and better half",
    "wewontgiveawaythepassword", "itsinfrontofyoureyesbutyourenotseeingit",
    "verylaststepisatruegiveawaypromised", "yinyang",
    "lastwordsbeforearchichoice", "thispassword", "matrixsumlist",
    "yourlastcommand", "secondanswer", "enter",
    "THEMATRIXHASYOU", "PRIVATEKEY", "SOURCECODES", "PRIMEBASICS",
]

def evp_bytes_to_key(password: bytes, salt: bytes, digest: str) -> tuple[bytes, bytes]:
    out = b""
    previous = b""
    while len(out) < 48:
        h = hashlib.new(digest)
        h.update(previous + password + salt)
        previous = h.digest()
        out += previous
    return out[:32], out[32:48]

def decrypt(ciphertext: bytes, key: bytes, iv: bytes) -> bytes | None:
    if len(ciphertext) % 16:
        return None
    try:
        dec = Cipher(algorithms.AES(key), modes.CBC(iv)).decryptor()
        padded = dec.update(ciphertext) + dec.finalize()
        pad = padded[-1]
        if not 1 <= pad <= 16 or padded[-pad:] != bytes([pad]) * pad:
            return None
        return padded[:-pad]
    except Exception:
        return None

def candidate_materials() -> dict[str, bytes]:
    out: dict[str, bytes] = {}
    def add(label: str, b: bytes):
        if b:
            out.setdefault(label, b)
    for i, phrase in enumerate(PHRASES):
        variants = {
            "literal": phrase.encode(),
            "lower": phrase.lower().encode(),
            "upper": phrase.upper().encode(),
            "letters": re.sub(r"[^A-Za-z]", "", phrase).encode(),
            "letters-lower": re.sub(r"[^A-Za-z]", "", phrase).lower().encode(),
            "letters-upper": re.sub(r"[^A-Za-z]", "", phrase).upper().encode(),
        }
        for form, value in variants.items():
            add(f"phrase-{i}-{form}", value)
            add(f"phrase-{i}-{form}-sha256", hashlib.sha256(value).digest())
    for order in (TOKENS, TOKENS[::-1]):
        for sep_name, sep in (("none", ""), ("space", " "), ("dash", "-"), ("underscore", "_")):
            value = sep.join(order).encode()
            add(f"tokens-{sep_name}", value)
            add(f"tokens-{sep_name}-sha256", hashlib.sha256(value).digest())
    for size in (2, 3, 4, 5, 6, 7):
        for combo in itertools.combinations(TOKENS, size):
            for order_name, seq in (("forward", combo), ("reverse", combo[::-1])):
                raw = "".join(seq).encode()
                add(f"token-combo-{size}-{order_name}", raw)
                add(f"token-combo-{size}-{order_name}-sha256", hashlib.sha256(raw).digest())
    # Exact SalPhaseIon stream boundaries: 91-symbol lead, 104-bit label, 570-symbol FAED tail.
    repo_root = Path(__file__).resolve().parents[5]
    transcription = (repo_root / "derived/transcriptions/salphaseion/textarea_0.txt").read_text(encoding="utf-8")
    compact = "".join(transcription.split())
    if len(compact) < 765:
        raise ValueError("SalPhaseIon transcription is shorter than the authenticated stream layout")
    lead91 = compact[:91].upper()
    label104 = compact[91:195]
    tail570 = compact[195:765].upper()
    if not re.fullmatch(r"[A-I]{91}", lead91) or not re.fullmatch(r"[ab]{104}", label104) or not re.fullmatch(r"[A-I]{570}", tail570):
        raise ValueError("SalPhaseIon lead/label/tail boundaries failed validation")
    for label, value in (("lead91", lead91), ("tail570", tail570),
                         ("tail570-even-rail", tail570[::2]), ("tail570-odd-rail", tail570[1::2]),
                         ("tail570-reversed", tail570[::-1])):
        raw = value.encode("ascii")
        add(f"salphaseion-{label}", raw)
        add(f"salphaseion-{label}-sha256", hashlib.sha256(raw).digest())
        add(f"salphaseion-{label}-letters-lower", value.lower().encode("ascii"))
    # Creator-stated Beaufort key, applied to the exact extracted streams.
    beaufort_key = "THEMATRIXHASYOU"
    def beaufort(text: str, key: str) -> str:
        return "".join(chr(65 + ((ord(key[i % len(key)]) - 65) - (ord(ch) - 65)) % 26)
                       for i, ch in enumerate(text))
    for stream_name, stream in (("lead91", lead91), ("tail570", tail570),
                                ("tail570-even", tail570[::2]), ("tail570-odd", tail570[1::2])):
        for key_name, key in (("forward", beaufort_key), ("reverse", beaufort_key[::-1])):
            transformed = beaufort(stream, key)
            raw = transformed.encode("ascii")
            add(f"beaufort-{stream_name}-{key_name}", raw)
            add(f"beaufort-{stream_name}-{key_name}-sha256", hashlib.sha256(raw).digest())
    # Bifid decryption of the 570-symbol FAED stream using the recovered 3x3 key square.
    square = "DBIFHCEGA"
    coordinates = {ch: (i // 3, i % 3) for i, ch in enumerate(square)}
    def bifid_decrypt(ciphertext: str, period: int) -> str:
        out = []
        for start in range(0, len(ciphertext), period):
            block = ciphertext[start:start + period]
            pairs = [coordinates[ch] for ch in block]
            flattened = [row for row, _ in pairs] + [col for _, col in pairs]
            for i in range(0, len(flattened), 2):
                row, col = flattened[i], flattened[i + 1]
                out.append(square[row * 3 + col])
        return "".join(out)
    bifid_period_results = {}
    for period in (570, 38, 26, 19, 13, 10, 7, 5, 3, 1):
        decoded = bifid_decrypt(tail570, period)
        bifid_period_results[str(period)] = decoded
        raw = decoded.encode("ascii")
        add(f"bifid-dbifhcega-period-{period}", raw)
        add(f"bifid-dbifhcega-period-{period}-sha256", hashlib.sha256(raw).digest())
        for key_name, key in (("forward", beaufort_key), ("reverse", beaufort_key[::-1])):
            transformed = beaufort(decoded, key)
            transformed_raw = transformed.encode("ascii")
            add(f"bifid-beaufort-period-{period}-{key_name}", transformed_raw)
            add(f"bifid-beaufort-period-{period}-{key_name}-sha256", hashlib.sha256(transformed_raw).digest())
    if not any(value.startswith("BTCSEEDDEOEMCKEADHBS") for value in bifid_period_results.values()):
        add("bifid-prefix-check-failed", b"no-period-matched-reported-prefix")
    # Recorded DBBI row/column sums and the creator's named matrixsumlist token.
    for label, value in {
        "dbbi-row-sums": "55656860496362",
        "dbbi-column-sums": "28384237243315343539263338",
        "dbbi-row-mod9": "1256408",
        "dbbi-column-mod9": "1261666783862",
        "matrixsumlist": "matrixsumlist",
        "architect-plaintext": (repo_root / "experiments/069-prime-balance-2026-10-13/architect.bin").read_text(encoding="ascii"),
    }.items():
        raw = value.encode("ascii")
        add(f"matrix-and-architect-{label}", raw)
        add(f"matrix-and-architect-{label}-sha256", hashlib.sha256(raw).digest())
    add("carried-code-raw", CARRIED_CODE)
    add("carried-code-hex-lower", CARRIED_CODE.hex().encode())
    add("carried-code-hex-upper", CARRIED_CODE.hex().upper().encode())
    add("carried-code-sha256", hashlib.sha256(CARRIED_CODE).digest())
    return out

def scalar_candidates(plain: bytes) -> list[tuple[str, bytes]]:
    candidates = []
    if len(plain) == 32:
        candidates.append(("raw32", plain))
    text = plain.decode("ascii", errors="ignore").strip()
    if re.fullmatch(r"[0-9a-fA-F]{64}", text):
        candidates.append(("hex32", bytes.fromhex(text)))
    for match in re.findall(r"(?<![0-9a-fA-F])[0-9a-fA-F]{64}(?![0-9a-fA-F])", text):
        candidates.append(("embedded-hex32", bytes.fromhex(match)))
    return candidates

def gate(scalar: bytes) -> dict | None:
    value = int.from_bytes(scalar, "big")
    if not 1 <= value < N:
        return None
    pub = PrivateKey(scalar).public_key
    pub_u, pub_c = pub.format(compressed=False), pub.format(compressed=True)
    hu, hc = hash160(pub_u), hash160(pub_c)
    prize = None
    serialization = None
    for prize_name, target_h160 in TARGETS.items():
        if hu == target_h160:
            prize, serialization = prize_name, "uncompressed"
            break
        if hc == target_h160:
            prize, serialization = prize_name, "compressed"
            break
    if not prize:
        return None
    return {
        "prize": prize, "serialization": serialization,
        "target_hash160": TARGETS[prize].hex(),
        "private_key_hex": scalar.hex(),
    }

def run() -> dict:
    blob = base64.b64decode(BLOB_B64, validate=True)
    if len(blob) != 96 or blob[:8] != b"Salted__":
        raise ValueError("terminal blob integrity check failed")
    salt, ciphertext = blob[8:16], blob[16:]
    if len(ciphertext) != 80:
        raise ValueError("unexpected ciphertext length")
    materials = candidate_materials()
    attempts, valid_padding, structured = 0, 0, 0
    matches, samples = [], []
    seen_plain = set()

    for label, material in materials.items():
        # OpenSSL EVP salted derivation (both documented digests).
        for digest in ("sha256", "md5"):
            key, iv = evp_bytes_to_key(material, salt, digest)
            attempts += 1
            plain = decrypt(ciphertext, key, iv)
            if plain is not None:
                valid_padding += 1
                if plain not in seen_plain:
                    seen_plain.add(plain)
                    samples.append({"label": label, "form": f"evp-{digest}", "length": len(plain),
                                    "sha256": hashlib.sha256(plain).hexdigest(),
                                    "preview": plain[:96].decode("ascii", "replace")})
                for kind, scalar in scalar_candidates(plain):
                    structured += 1
                    match = gate(scalar)
                    if match:
                        matches.append({"source": label, "form": f"evp-{digest}", "kind": kind, **match})
        # Direct SHA256-key/zero-IV and raw-32-key/zero-IV variants.
        for form, key in (("sha256-zero-iv", hashlib.sha256(material).digest()),
                          ("raw32-zero-iv", material if len(material) == 32 else b"")):
            if not key:
                continue
            attempts += 1
            plain = decrypt(ciphertext, key, bytes(16))
            if plain is not None:
                valid_padding += 1
                if plain not in seen_plain:
                    seen_plain.add(plain)
                    samples.append({"label": label, "form": form, "length": len(plain),
                                    "sha256": hashlib.sha256(plain).hexdigest(),
                                    "preview": plain[:96].decode("ascii", "replace")})
                for kind, scalar in scalar_candidates(plain):
                    structured += 1
                    match = gate(scalar)
                    if match:
                        matches.append({"source": label, "form": form, "kind": kind, **match})

    result = {
        "schema": "phase32-final-aes-rebuild-v1",
        "blob": {"length": len(blob), "salt_hex": salt.hex(), "ciphertext_length": len(ciphertext),
                 "sha256": hashlib.sha256(blob).hexdigest()},
        "candidate_materials": len(materials),
        "attempts": attempts, "valid_padding_events": valid_padding,
        "unique_plaintexts": len(seen_plain), "structured_scalar_candidates": structured,
        "status": "EXACT_TARGET_MATCH" if matches else (
            "STRUCTURED_PLAINTEXT_NO_TARGET" if structured else (
                "PADDING_ONLY" if valid_padding else "NO_MATCH_IN_ENUMERATED_FAMILY")),
        "matches": matches,
        "plaintext_diagnostics": samples[:100],
        "scope": "Clue-grounded phrase/token/carried-code family; not an exhaustive proof.",
    }
    out = Path(__file__).with_name("phase32_final_aes_rebuild.json")
    out.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return result

if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
