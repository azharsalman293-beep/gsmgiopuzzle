#!/usr/bin/env python3
"""Bounded probe: add the red divider as row 15, then prime-select 46 nibbles."""
from __future__ import annotations

import base64
import hashlib
import importlib.util
import re
import json
import math
import sys
import subprocess
import tempfile
from collections import Counter
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
IMAGE = ROOT / "raw/github/Naddiseo-gsmgio-5btc-puzzle/working/puzzle.png"
ARCHITECT = ROOT / "experiments/069-prime-balance-2026-10-13/architect.bin"
sys.path.insert(0, str(ROOT / "experiments/069-prime-balance-2026-10-13"))
import offline_oracle as ORACLE  # noqa: E402

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (63, 72, 204)
YELLOW = (255, 242, 0)
OFF_WHITE = (254, 254, 254)
RED = (237, 28, 36)
DIGITS = {BLACK: 0, WHITE: 9, BLUE: 6, YELLOW: 4, OFF_WHITE: 9}


def primes_upto(n: int) -> list[int]:
    out = []
    for value in range(2, n + 1):
        if all(value % d for d in range(2, math.isqrt(value) + 1)):
            out.append(value)
    return out




def vic_decode(digits: str) -> str:
    alphabet = "FUBCDORA.LETHINGKYMVPS.JQZXW"
    row_digits = ("1", "4")
    top_digits = [str(v) for v in range(10) if str(v) not in row_digits]
    table = {digit: alphabet[i] for i, digit in enumerate(top_digits)}
    for row, prefix in enumerate(row_digits):
        for value in range(10):
            table[prefix + str(value)] = alphabet[8 + row * 10 + value]
    out = []
    i = 0
    while i < len(digits):
        width = 2 if digits[i] in row_digits else 1
        code = digits[i:i + width]
        if len(code) != width or code not in table:
            raise AssertionError(f"invalid VIC code at {i}: {code}")
        out.append(table[code])
        i += width
    return "".join(out)

def vic_decode_trace(digits: str) -> tuple[str, list[str]]:
    alphabet = "FUBCDORA.LETHINGKYMVPS.JQZXW"
    row_digits = ("1", "4")
    top_digits = [str(v) for v in range(10) if str(v) not in row_digits]
    table = {digit: alphabet[i] for i, digit in enumerate(top_digits)}
    for row, prefix in enumerate(row_digits):
        for value in range(10):
            table[prefix + str(value)] = alphabet[8 + row * 10 + value]
    out = []
    double_codes = []
    i = 0
    while i < len(digits):
        width = 2 if digits[i] in row_digits else 1
        code = digits[i:i + width]
        if len(code) != width or code not in table:
            raise AssertionError(f"invalid VIC code at {i}: {code}")
        if width == 2:
            double_codes.append(code)
        out.append(table[code])
        i += width
    return "".join(out), double_codes
def matrix_inverse_mod(matrix: list[list[int]], modulus: int) -> list[list[int]] | None:
    n = len(matrix)
    aug = [list(row) + [int(i == j) for j in range(n)] for i, row in enumerate(matrix)]
    for col in range(n):
        pivot = next((r for r in range(col, n) if math.gcd(aug[r][col], modulus) == 1), None)
        if pivot is None:
            return None
        aug[col], aug[pivot] = aug[pivot], aug[col]
        inv = pow(aug[col][col], -1, modulus)
        aug[col] = [(value * inv) % modulus for value in aug[col]]
        for r in range(n):
            if r == col:
                continue
            factor = aug[r][col]
            aug[r] = [(aug[r][j] - factor * aug[col][j]) % modulus for j in range(2 * n)]
    return [row[n:] for row in aug]

def hill_transform(text: str, matrix: list[list[int]], row_vector: bool) -> str:
    n = len(matrix)
    if len(text) % n:
        raise AssertionError(f"Hill input length {len(text)} is not divisible by {n}")
    out = []
    for start in range(0, len(text), n):
        block = [ord(ch) - 65 for ch in text[start:start + n]]
        if row_vector:
            values = [sum(block[i] * matrix[i][j] for i in range(n)) % 26 for j in range(n)]
        else:
            values = [sum(matrix[i][j] * block[j] for j in range(n)) % 26 for i in range(n)]
        out.extend(chr(value + 65) for value in values)
    return "".join(out)

def hill_transform_a1(text: str, matrix: list[list[int]], row_vector: bool) -> str:
    n = len(matrix)
    if len(text) % n:
        raise AssertionError(f"Hill A=1 input length {len(text)} is not divisible by {n}")
    out = []
    for start in range(0, len(text), n):
        block = [(ord(ch) - 64) % 26 for ch in text[start:start + n]]
        if row_vector:
            values = [sum(block[i] * matrix[i][j] for i in range(n)) % 26 for j in range(n)]
        else:
            values = [sum(matrix[i][j] * block[j] for j in range(n)) % 26 for i in range(n)]
        out.extend(chr(((value - 1) % 26) + 65) for value in values)
    return "".join(out)
def hill_transform_interleaved(text: str, matrix: list[list[int]], row_vector: bool, a1: bool) -> str:
    if len(text) != 476:
        raise AssertionError("interleaved Hill input must be 476 letters")
    streams = [text[i::7] for i in range(7)]
    output_streams = [[] for _ in range(7)]
    for pos in range(68):
        block = [((ord(streams[i][pos]) - (64 if a1 else 65)) % 26) for i in range(7)]
        if row_vector:
            values = [sum(block[i] * matrix[i][j] for i in range(7)) % 26 for j in range(7)]
        else:
            values = [sum(matrix[i][j] * block[j] for j in range(7)) % 26 for i in range(7)]
        for i, value in enumerate(values):
            output_streams[i].append(chr(((value - 1) % 26) + 65) if a1 else chr(value + 65))
    return "".join(output_streams[i][pos] for pos in range(68) for i in range(7))
def poly_decrypt(text: str, key: str, method: str) -> str:
    out = []
    for i, ch in enumerate(text):
        value = ord(ch) - 65
        shift = ord(key[i % len(key)]) - 65
        plain = (shift - value) % 26 if method == "beaufort" else (value - shift) % 26
        out.append(chr(plain + 65))
    return "".join(out)

def seven_key_transform(source: str, keys: list[str], layout: str, method: str) -> str:
    if len(source) != 476 or len(keys) != 7:
        raise AssertionError("seven-key transform requires 476 source letters and seven 7-letter keys")
    if layout == "contiguous":
        parts = [source[i * 68:(i + 1) * 68] for i in range(7)]
        decoded = [poly_decrypt(parts[i], keys[i], method) for i in range(7)]
        return "".join(decoded)
    if layout == "interleaved":
        streams = [source[i::7] for i in range(7)]
        decoded = [poly_decrypt(streams[i], keys[i], method) for i in range(7)]
        out = [""] * len(source)
        for i, stream in enumerate(decoded):
            for j, ch in enumerate(stream):
                out[j * 7 + i] = ch
        return "".join(out)
    if layout == "block_cycle":
        blocks = [source[i:i + 7] for i in range(0, len(source), 7)]
        decoded = [poly_decrypt(block, keys[i % 7], method) for i, block in enumerate(blocks)]
        return "".join(decoded)
    raise AssertionError(f"unknown seven-key layout: {layout}")
def two_half_password_transform(source: str, first_key: str, second_key: str, method: str) -> str:
    if len(source) != 476 or len(source[:238]) != 238 or len(source[238:]) != 238:
        raise AssertionError("half/better-half transform requires two 238-letter halves")
    return poly_decrypt(source[:238], first_key, method) + poly_decrypt(source[238:], second_key, method)
def seven_key_block_transpose(source: str, keys: list[str], decrypt: bool) -> str:
    if len(source) != 476 or len(keys) != 7:
        raise AssertionError("block transpose requires 476 source letters and seven 7-letter keys")
    out = []
    for block_index in range(68):
        block = source[block_index * 7:(block_index + 1) * 7]
        key = keys[block_index % 7]
        order = sorted(range(7), key=lambda i: (key[i], i))
        if decrypt:
            restored = [""] * 7
            for j, source_index in enumerate(order):
                restored[source_index] = block[j]
            out.extend(restored)
        else:
            out.extend(block[i] for i in order)
    return "".join(out)
def english_shape(text: str) -> dict:
    common = ("THE", "AND", "ING", "ENT", "ION", "HER", "FOR", "THA", "NTH", "INT", "ERE", "TIO", "TER", "EST", "ERS", "ATI", "HAT", "ATE", "ALL", "ETH", "HES", "VER", "HIS", "OFT", "ITH", "YOU", "WAS", "ARE", "NOT", "BUT", "HAVE", "THAT")
    hits = sum(text.count(token) for token in common)
    markers = ("PRIVATEKEY", "HALFBETTERHALF", "SEVEN", "PASSWORD", "SOURCE", "REINSERT", "PRIME", "BTCSEED", "YOUWON", "CIAOBELLAO", "FUNDSTOLIVE")
    return {
        "trigram_hits": hits,
        "trigram_rate": round(hits / max(1, len(text) - 2), 5),
        "known_marker_hits": [marker for marker in markers if marker in text],
        "sha256": hashlib.sha256(text.encode("ascii")).hexdigest(),
    }

def openssl_decrypt(blob_path: Path, cipher: str, kdf: str, password: bytes) -> tuple[bool, bytes]:
    command = ["openssl", "enc", "-d", "-" + cipher, "-pass", "stdin", "-in", str(blob_path), "-provider", "default", "-provider", "legacy"]
    if kdf == "pbkdf2-sha256":
        command.extend(["-pbkdf2", "-iter", "10000", "-md", "sha256"])
    else:
        command.extend(["-md", kdf])
    result = subprocess.run(command, input=password + b"\n", capture_output=True, check=False)
    return result.returncode == 0, result.stdout

def safe_plaintext_summary(plain: bytes) -> dict:
    printable = sum(32 <= byte <= 126 for byte in plain) / max(1, len(plain))
    text = plain.decode("ascii", errors="ignore").upper()
    markers = ("PRIVATEKEY", "HALFBETTERHALF", "SEVEN", "PASSWORD", "SOURCE", "REINSERT", "PRIME", "BTCSEED", "YOUWON", "CIAOBELLAO", "FUNDSTOLIVE")
    return {
        "length": len(plain),
        "sha256": hashlib.sha256(plain).hexdigest(),
        "printable_fraction": round(printable, 4),
        "known_marker_hits": [marker for marker in markers if marker in text],
        "hex64_present": re.search(rb"[0-9a-fA-F]{64}", plain) is not None,
        "wif_like_present": re.search(rb"[5KL][1-9A-HJ-NP-Za-km-z]{50}", plain) is not None,
    }
def main() -> None:
    image = Image.open(IMAGE).convert("RGB")
    if image.size != (1048, 1556):
        raise AssertionError(f"unexpected poster dimensions: {image.size}")

    # The bunny grid is 1047 or 1048 square; resolve its exact edge from the red divider.
    grid_width = None  # resolved from the detected divider's top edge
    red_rows = []
    red_counts = []
    for y in range(image.height):
        count = sum(
            1 for x in range(image.width)
            if (lambda q: q[0] > 200 and q[1] < 70 and q[2] < 90)(image.getpixel((x, y)))
        )
        if count:
            red_counts.append((y, count))
        if count >= int(image.width * 0.95):
            red_rows.append(y)
    if len(red_rows) != 15 or red_rows != list(range(red_rows[0], red_rows[0] + 15)):
        raise AssertionError(f"red divider geometry changed: rows={red_rows}, red_counts={red_counts[:40]}")
    red_start = red_rows[0]
    if red_start not in (1047, 1048):
        raise AssertionError(f"unexpected grid height before red divider: {red_start}")
    grid_width = red_start

    grid = []
    offwhite_positions = []
    color_counts = {}
    cell = 75  # source rabbit image is 25px per cell, enlarged 3x
    for r in range(14):
        row = []
        for c in range(14):
            x0, x1 = c * cell, min((c + 1) * cell, grid_width)
            y0, y1 = r * cell, min((r + 1) * cell, grid_width)
            counts = Counter(
                image.getpixel((x, y))
                for y in range(y0, y1)
                for x in range(x0, x1)
            )
            rgb = counts.most_common(1)[0][0]
            if rgb not in DIGITS:
                raise AssertionError(f"unexpected grid colour at {(r, c)}: {rgb}")
            color_counts[rgb] = color_counts.get(rgb, 0) + 1
            value = DIGITS[rgb]
            if rgb == OFF_WHITE:
                offwhite_positions.append((r, c, r * 14 + c + 1))
                value = 0  # explicit zeroing clue
            row.append(value)
        grid.append(row)

    if len(offwhite_positions) != 1 or offwhite_positions[0][2] != 103:
        raise AssertionError(f"off-white cell moved: {offwhite_positions}")

    base_total_zeroed = sum(map(sum, grid))
    base_total_unzeroed = base_total_zeroed + 9
    if (base_total_unzeroed, base_total_zeroed) != (900, 891):
        raise AssertionError(
            f"grid checksum mismatch: unzeroed={base_total_unzeroed}, zeroed={base_total_zeroed}"
        )

    # The line spans all 14 columns; each column contributes one red resistor
    # value. This turns the 14x14 grid into a 15x14 matrix.
    matrix = grid + [[2] * 14]
    flat = [value for row in matrix for value in row]
    if len(flat) != 210 or sum(flat) != 919:
        raise AssertionError("augmented matrix dimensions or total changed")

    prime_positions = primes_upto(210)  # 1-based positions
    if len(prime_positions) != 46:
        raise AssertionError("pi(210) != 46")

    selected = "".join(str(flat[p - 1]) for p in prime_positions)
    if len(selected) != 46 or any(ch not in "02469" for ch in selected):
        raise AssertionError("prime-selected stream is not 46 hexadecimal nibbles")
    payload = bytes.fromhex(selected)
    if len(payload) != 23:
        raise AssertionError("46 nibbles did not produce 23 bytes")

    row_sums = [sum(row) for row in matrix]
    col_sums = [sum(matrix[r][c] for r in range(15)) for c in range(14)]
    matrixsumlist = row_sums + col_sums
    list_prime_positions = primes_upto(len(matrixsumlist))
    prime_list_values = [matrixsumlist[p - 1] for p in list_prime_positions]

    architect = ARCHITECT.read_text(encoding="ascii")
    if len(architect) != 1539:
        raise AssertionError("Architect plaintext length changed")

    html = (ROOT / "raw/web/live/salphaseion/response.bin").read_text(encoding="utf-8")
    textareas = re.findall(r"<textarea[^>]*>(.*?)</textarea>", html, re.S)
    if len(textareas) != 2:
        raise AssertionError(f"expected two SalPhaseIon textareas, got {len(textareas)}")
    cosmic = base64.b64decode("".join(textareas[1].split()), validate=True)
    blobs = ORACLE.primary_blobs()
    blobs["cosmic"] = cosmic

    def safe_oracle(material: bytes) -> dict:
        result = ORACLE.evaluate(material, blobs)
        password_forms = {
            "direct": material,
            "sha256-hex": hashlib.sha256(material).hexdigest().encode("ascii"),
            "sha256-raw": hashlib.sha256(material).digest(),
        }
        for event in result["padding_only_events"]:
            plain = ORACLE.decrypt(blobs[event["blob"]], password_forms[event["password_form"]], event["kdf"])
            printable = sum(32 <= byte <= 126 for byte in plain) / max(1, len(plain))
            event["printable_fraction"] = round(printable, 4)
            event["all_ascii_printable"] = all(32 <= byte <= 126 for byte in plain)
            event["first8_hex"] = plain[:8].hex()
            event["last8_hex"] = plain[-8:].hex()
        return {
            "direct_hit_count": len(result["direct_hits"]),
            "direct_hits": [
                {k: v for k, v in hit.items() if k != "key_hex"}
                for hit in result["direct_hits"]
            ],
            "lock_hit_count": len(result["lock_hits"]),
            "lock_hits": [
                {k: v for k, v in hit.items() if k != "key_hex"}
                for hit in result["lock_hits"]
            ],
            "padding_only_events": result["padding_only_events"],
        }

    b07_path = ROOT / "experiments/074-oracle-recheck-2026-11-29/scripts/b07_prime_reinsertion.py"
    spec = importlib.util.spec_from_file_location("b07_prime_reinsertion", b07_path)
    if spec is None or spec.loader is None:
        raise AssertionError("could not load preregistered B07 reinsertion rules")
    b07 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(b07)
    tail570 = b07.load_tail570()
    reinsertion_password_results = {}
    reinserted_texts = {}
    for rule in b07.RULES:
        reinserted, _offsets = rule["fn"](tail570)
        if len(reinserted) == 476:
            reinserted_texts[rule["id"]] = reinserted.upper()
        for material_name, material in b07.materials_for(reinserted).items():
            reinsertion_password_results[rule["id"] + "/" + material_name] = {
                "output_length": len(reinserted),
                "output_sha256": hashlib.sha256(reinserted.encode("ascii")).hexdigest(),
                "material_length": len(material),
                "material_sha256": hashlib.sha256(material).hexdigest(),
                "oracle": safe_oracle(material),
            }

    original_row_sums = [sum(row) for row in grid]
    original_column_sums = [sum(grid[r][c] for r in range(14)) for c in range(14)]
    matrixsumlist_rc = original_row_sums + original_column_sums
    matrixsumlist_cr = original_column_sums + original_row_sums
    half_better_half_results = {}
    matrixsum_key_text = vic_decode("".join(f"{value:02d}" for value in matrixsumlist_rc))
    key_half_25 = matrixsum_key_text[:25]
    key_half_24 = matrixsum_key_text[25:]
    interleaved_hill_results = {}
    for order_name, sums in (("rows_then_columns", matrixsumlist_rc), ("columns_then_rows", matrixsumlist_cr)):
        key_text_for_hill = vic_decode("".join(f"{value:02d}" for value in sums))
        key_matrix_a0 = [[ord(key_text_for_hill[r * 7 + col]) - 65 for col in range(7)] for r in range(7)]
        key_matrix_a1 = [[(ord(key_text_for_hill[r * 7 + col]) - 64) % 26 for col in range(7)] for r in range(7)]
        for convention, matrix, a1 in (("A0", key_matrix_a0, False), ("A1", key_matrix_a1, True)):
            inverse = matrix_inverse_mod(matrix, 26)
            transforms = [("encrypt_column_vector", matrix, False), ("encrypt_row_vector", matrix, True)]
            if inverse is not None:
                transforms.extend([("decrypt_column_vector", inverse, False), ("decrypt_row_vector", inverse, True)])
            for rule_id, source_text in reinserted_texts.items():
                for transform_name, transform_matrix, row_vector in transforms:
                    transformed = hill_transform_interleaved(source_text, transform_matrix, row_vector, a1)
                    name = "/".join((order_name, convention, rule_id, transform_name))
                    interleaved_hill_results[name] = {
                        "source_length": len(source_text),
                        "invertible_mod26": inverse is not None,
                        "output": english_shape(transformed),
                    }
    matrixsum_key_rows = [matrixsum_key_text[i * 7:(i + 1) * 7] for i in range(7)]
    matrixsum_key_columns = ["".join(matrixsum_key_text[r * 7 + col] for r in range(7)) for col in range(7)]
    _trace_text, matrixsum_double_codes = vic_decode_trace("".join(f"{value:02d}" for value in matrixsumlist_rc))
    matrixsum_double_code_letters = "".join(vic_decode_trace(code)[0] for code in matrixsum_double_codes)
    matrixsum_key_materials = {
        "full49": matrixsum_key_text.encode("ascii"),
        "first25": key_half_25.encode("ascii"),
        "last24": key_half_24.encode("ascii"),
        "last24_then_first25": (key_half_24 + key_half_25).encode("ascii"),
    }
    matrixsum_key_materials.update({
        "row_" + str(i + 1): key.encode("ascii") for i, key in enumerate(matrixsum_key_rows)
    })
    matrixsum_key_materials.update({
        "column_" + str(i + 1): key.encode("ascii") for i, key in enumerate(matrixsum_key_columns)
    })
    matrixsum_key_materials["seven_double_code_letters"] = matrixsum_double_code_letters.encode("ascii")
    matrixsum_key_materials["seven_double_codes_digits"] = "".join(matrixsum_double_codes).encode("ascii")
    matrixsum_key_oracle_results = {name: safe_oracle(material) for name, material in matrixsum_key_materials.items()}
    phase32_last_seven_words = ["AND", "THEY", "ALSO", "NEED", "FUNDS", "TO", "LIVE"]
    phase32_words_concat = "".join(phase32_last_seven_words)
    phase32_words_interleaved = "".join(word[i] for i in range(max(map(len, phase32_last_seven_words))) for word in phase32_last_seven_words if i < len(word))
    literal_instruction_materials = {
        "architect_last_token_CIAOBELLAO": b"CIAOBELLAO",
        "literal_lastwordsbeforearchichoice": b"lastwordsbeforearchichoice",
        "literal_thispassword": b"thispassword",
        "literal_matrixsumlist": b"matrixsumlist",
        "literal_enter": b"enter",
        "last_seven_words_spaced": " ".join(phase32_last_seven_words).encode("ascii"),
        "last_seven_words_concat": phase32_words_concat.encode("ascii"),
        "last_seven_words_reverse": phase32_words_concat[::-1].encode("ascii"),
        "last_seven_words_interleaved": phase32_words_interleaved.encode("ascii"),
        "last_seven_words_initials": "".join(word[0] for word in phase32_last_seven_words).encode("ascii"),
        "last_seven_words_finals": "".join(word[-1] for word in phase32_last_seven_words).encode("ascii"),
        "last_phrase_they_also_need_funds_to_live": "THEYALSONEEDFUNDSTOLIVE".encode("ascii"),
        "last_phrase_need_funds_to_live": "NEEDFUNDSTOLIVE".encode("ascii"),
        "last_phrase_funds_to_live": "FUNDSTOLIVE".encode("ascii"),
    }
    literal_instruction_materials.update({
        "last_word_" + str(i + 1) + "_" + word.lower(): word.encode("ascii") for i, word in enumerate(phase32_last_seven_words)
    })
    literal_instruction_oracle_results = {name: safe_oracle(material) for name, material in literal_instruction_materials.items()}
    openssl_cipher_names = (
        "aes-128-cbc", "aes-192-cbc", "aes-256-cbc",
        "aes-128-ecb", "aes-192-ecb", "aes-256-ecb",
        "aria-128-cbc", "aria-192-cbc", "aria-256-cbc",
        "camellia-128-cbc", "camellia-192-cbc", "camellia-256-cbc",
        "des-ede3-cbc", "bf-cbc", "cast5-cbc", "seed-cbc",
    )
    openssl_materials = {}
    for rule in b07.RULES:
        reinserted, _ = rule["fn"](tail570)
        for material_name, material in b07.materials_for(reinserted).items():
            openssl_materials[rule["id"] + "/" + material_name] = material
    for name, material in matrixsum_key_materials.items():
        openssl_materials["matrixsum/" + name] = material
    for name, material in literal_instruction_materials.items():
        openssl_materials["literal/" + name] = material
    openssl_passwords = {}
    for name, material in openssl_materials.items():
        openssl_passwords[name + "/direct"] = material
        openssl_passwords[name + "/sha256hex"] = hashlib.sha256(material).hexdigest().encode("ascii")
    openssl_events = []
    openssl_padding_only_count = 0
    openssl_unavailable = []
    with tempfile.TemporaryDirectory() as temp_dir:
        temp_root = Path(temp_dir)
        blob_paths = {}
        for blob_name, blob_bytes in blobs.items():
            blob_path = temp_root / (blob_name + ".bin")
            blob_path.write_bytes(blob_bytes)
            blob_paths[blob_name] = blob_path
        plain_control = temp_root / "control.plain"
        encrypted_control = temp_root / "control.enc"
        plain_control.write_bytes(b"GSMG_OPENSSL_CONTROL_OK")
        enc_cmd = ["openssl", "enc", "-aes-256-cbc", "-salt", "-md", "sha256", "-pass", "stdin", "-in", str(plain_control), "-out", str(encrypted_control), "-provider", "default", "-provider", "legacy"]
        enc_result = subprocess.run(enc_cmd, input=b"control-pass\n", capture_output=True, check=False)
        control_ok = enc_result.returncode == 0
        if control_ok:
            control_ok, control_plain = openssl_decrypt(encrypted_control, "aes-256-cbc", "sha256", b"control-pass")
            control_ok = control_ok and control_plain == b"GSMG_OPENSSL_CONTROL_OK"
        supported_text = subprocess.run(["openssl", "enc", "-list"], capture_output=True, text=True, check=False).stdout
        supported = set(re.findall(r"-([a-zA-Z0-9-]+)", supported_text))
        for cipher in openssl_cipher_names:
            if cipher not in supported:
                openssl_unavailable.append(cipher)
                continue
            for kdf in ("md5", "sha256", "pbkdf2-sha256"):
                for material_name, password in openssl_passwords.items():
                    for blob_name, blob_path in blob_paths.items():
                        ok, plain = openssl_decrypt(blob_path, cipher, kdf, password)
                        if not ok:
                            continue
                        summary = safe_plaintext_summary(plain)
                        if summary["printable_fraction"] >= 0.70 or summary["known_marker_hits"] or summary["hex64_present"] or summary["wif_like_present"]:
                            openssl_events.append({"cipher": cipher, "kdf": kdf, "material": material_name, "blob": blob_name, "plaintext": summary})
                        else:
                            openssl_padding_only_count += 1
    openssl16_probe = {
        "positive_control_pass": control_ok,
        "cipher_count_requested": len(openssl_cipher_names),
        "cipher_count_supported": len(openssl_cipher_names) - len(openssl_unavailable),
        "unsupported_ciphers": openssl_unavailable,
        "material_count": len(openssl_materials),
        "password_forms_per_material": 2,
        "kdf_modes": ["md5", "sha256", "pbkdf2-sha256 (10000 iterations)"],
        "blob_names": list(blobs.keys()),
        "padding_only_success_count": openssl_padding_only_count,
        "readable_or_keylike_events": openssl_events,
    }
    junction_source = reinserted_texts.get("R2_junction")
    if junction_source is None or len(junction_source) != 476:
        raise AssertionError("R2_junction 476-letter source is missing")
    for key_order, first_key, second_key in (
        ("25_then_24", key_half_25, key_half_24),
        ("24_then_25", key_half_24, key_half_25),
    ):
        for method in ("beaufort", "vigenere"):
            transformed = two_half_password_transform(junction_source, first_key, second_key, method)
            name = key_order + "/" + method
            half_better_half_results[name] = {
                "source_split": [238, 238],
                "key_lengths": [len(first_key), len(second_key)],
                "key_sha256": [hashlib.sha256(first_key.encode("ascii")).hexdigest(), hashlib.sha256(second_key.encode("ascii")).hexdigest()],
                "output": english_shape(transformed),
            }
    seven_password_probe_results = {}
    for rule_id, source_text in reinserted_texts.items():
        for layout in ("interleaved", "contiguous", "block_cycle"):
            for method in ("beaufort", "vigenere"):
                transformed = seven_key_transform(source_text, phase32_last_seven_words, layout, method)
                name = "/".join(("phase32_last_seven_words", rule_id, layout, method))
                seven_password_probe_results[name] = {
                    "source_length": len(source_text),
                    "key_lengths": [len(word) for word in phase32_last_seven_words],
                    "output": english_shape(transformed),
                }
    for order_name, sums in (("rows_then_columns", matrixsumlist_rc), ("columns_then_rows", matrixsumlist_cr)):
        key_text = vic_decode("".join(f"{value:02d}" for value in sums))
        row_keys = [key_text[i * 7:(i + 1) * 7] for i in range(7)]
        column_keys = ["".join(key_text[r * 7 + col] for r in range(7)) for col in range(7)]
        for key_orientation, keys in (("rows", row_keys), ("columns", column_keys)):
            for rule_id, source_text in reinserted_texts.items():
                for decrypt in (False, True):
                    transformed = seven_key_block_transpose(source_text, keys, decrypt)
                    name = "/".join((order_name, key_orientation, rule_id, "blockwise_columnar", "decrypt" if decrypt else "encrypt"))
                    seven_password_probe_results[name] = {
                        "source_length": len(source_text),
                        "key_lengths": [len(key) for key in keys],
                        "key_sha256": [hashlib.sha256(key.encode("ascii")).hexdigest() for key in keys],
                        "output": english_shape(transformed),
                    }
        for key_orientation, keys in (("rows", row_keys), ("columns", column_keys)):
            for rule_id, source_text in reinserted_texts.items():
                for layout in ("interleaved", "contiguous", "block_cycle"):
                    for method in ("beaufort", "vigenere"):
                        transformed = seven_key_transform(source_text, keys, layout, method)
                        name = "/".join((order_name, key_orientation, rule_id, layout, method))
                        seven_password_probe_results[name] = {
                            "source_length": len(source_text),
                            "key_lengths": [len(key) for key in keys],
                            "key_sha256": [hashlib.sha256(key.encode("ascii")).hexdigest() for key in keys],
                            "output": english_shape(transformed),
                        }
    vic_matrix_keys = {}
    hill_probe_results = {}
    for order_name, sums in (("rows_then_columns", matrixsumlist_rc), ("columns_then_rows", matrixsumlist_cr)):
        digit_stream = "".join(f"{value:02d}" for value in sums)
        key_text = vic_decode(digit_stream)
        if len(key_text) != 49:
            raise AssertionError(f"VIC matrix key length for {order_name}: {len(key_text)}")
        key_matrix = [[ord(key_text[r * 7 + c]) - 65 for c in range(7)] for r in range(7)]
        inverse = matrix_inverse_mod(key_matrix, 26)
        vic_matrix_keys[order_name] = {"digits": digit_stream, "key_text": key_text, "shape": [7, 7], "invertible_mod26": inverse is not None}
        if inverse is not None:
            for rule_id, source_text in reinserted_texts.items():
                for transform_name, transform_matrix, row_vector in (
                    ("A0_decrypt_column_vector", inverse, False),
                    ("A0_decrypt_row_vector", inverse, True),
                    ("A0_encrypt_column_vector", key_matrix, False),
                    ("A0_encrypt_row_vector", key_matrix, True),
                ):
                    transformed = hill_transform(source_text, transform_matrix, row_vector)
                    hill_probe_results[order_name + "/" + rule_id + "/" + transform_name] = {
                        "source_length": len(source_text),
                        "source_sha256": hashlib.sha256(source_text.encode("ascii")).hexdigest(),
                        "output": english_shape(transformed),
                    }
        key_matrix_a1 = [[(ord(key_text[r * 7 + c]) - 64) % 26 for c in range(7)] for r in range(7)]
        inverse_a1 = matrix_inverse_mod(key_matrix_a1, 26)
        vic_matrix_keys[order_name]["A1_invertible_mod26"] = inverse_a1 is not None
        if inverse_a1 is not None:
            for rule_id, source_text in reinserted_texts.items():
                for transform_name, transform_matrix, row_vector in (
                    ("A1_decrypt_column_vector", inverse_a1, False),
                    ("A1_decrypt_row_vector", inverse_a1, True),
                    ("A1_encrypt_column_vector", key_matrix_a1, False),
                    ("A1_encrypt_row_vector", key_matrix_a1, True),
                ):
                    transformed = hill_transform_a1(source_text, transform_matrix, row_vector)
                    hill_probe_results[order_name + "/" + rule_id + "/" + transform_name] = {
                        "source_length": len(source_text),
                        "source_sha256": hashlib.sha256(source_text.encode("ascii")).hexdigest(),
                        "output": english_shape(transformed),
                    }

    matrix_prime_positions = primes_upto(28)
    prime_sums_rc = [matrixsumlist_rc[p - 1] for p in matrix_prime_positions]
    prime_sums_cr = [matrixsumlist_cr[p - 1] for p in matrix_prime_positions]
    matrixsum_materials = {
        "rows_then_columns_ascii": bytes(matrixsumlist_rc),
        "columns_then_rows_ascii": bytes(matrixsumlist_cr),
        "rows_then_columns_decimal": "".join(map(str, matrixsumlist_rc)).encode("ascii"),
        "columns_then_rows_decimal": "".join(map(str, matrixsumlist_cr)).encode("ascii"),
        "rows_then_columns_csv": ",".join(map(str, matrixsumlist_rc)).encode("ascii"),
        "columns_then_rows_csv": ",".join(map(str, matrixsumlist_cr)).encode("ascii"),
        "prime_sums_rows_then_columns_ascii": bytes(prime_sums_rc),
        "prime_sums_columns_then_rows_ascii": bytes(prime_sums_cr),
        "prime_sums_rows_then_columns_decimal": "".join(map(str, prime_sums_rc)).encode("ascii"),
        "prime_sums_columns_then_rows_decimal": "".join(map(str, prime_sums_cr)).encode("ascii"),
    }
    matrixsum_oracle_results = {name: safe_oracle(material) for name, material in matrixsum_materials.items()}
    # Treat the single red divider as one resistor-coded value (red=2),
    # appended to the 28-entry original-grid matrixsumlist; do not add a row.
    matrixsum_rc_red = matrixsumlist_rc + [2]
    matrixsum_cr_red = matrixsumlist_cr + [2]
    prime_positions_29 = primes_upto(29)
    prime_sums_rc_red = [matrixsum_rc_red[p - 1] for p in prime_positions_29]
    prime_sums_cr_red = [matrixsum_cr_red[p - 1] for p in prime_positions_29]
    matrixsum_red_materials = {
        "rows_then_columns_red_ascii": bytes(matrixsum_rc_red),
        "columns_then_rows_red_ascii": bytes(matrixsum_cr_red),
        "rows_then_columns_red_decimal": "".join(map(str, matrixsum_rc_red)).encode("ascii"),
        "columns_then_rows_red_decimal": "".join(map(str, matrixsum_cr_red)).encode("ascii"),
        "prime_sums_rows_then_columns_red_ascii": bytes(prime_sums_rc_red),
        "prime_sums_columns_then_rows_red_ascii": bytes(prime_sums_cr_red),
        "prime_sums_rows_then_columns_red_decimal": "".join(map(str, prime_sums_rc_red)).encode("ascii"),
        "prime_sums_columns_then_rows_red_decimal": "".join(map(str, prime_sums_cr_red)).encode("ascii"),
    }
    matrixsum_red_oracle_results = {name: safe_oracle(material) for name, material in matrixsum_red_materials.items()}

    oracle_results = {
        "matrixsumlist_materials": matrixsum_oracle_results,
        "vic_matrix_keys_from_matrixsumlist": vic_matrix_keys,
        "hill_7x7_reinsertion_tests": hill_probe_results,
        "hill_7x7_interleaved_stream_tests": interleaved_hill_results,
        "seven_intertwined_password_tests": seven_password_probe_results,
        "half_and_better_half_two_key_tests": half_better_half_results,
        "vic_matrix_key_halves_as_materials": matrixsum_key_oracle_results,
        "literal_instruction_materials": literal_instruction_oracle_results,
        "phase32_last_seven_words": phase32_last_seven_words,
        "openssl16_probe": openssl16_probe,
        "matrixsumlist_with_single_red_value_2": matrixsum_red_oracle_results,
        "raw_23_bytes": safe_oracle(payload),
        "46_hex_char_text": safe_oracle(selected.encode("ascii")),
        "first_hint_answer_HASHTHETEXT": safe_oracle(b"HASHTHETEXT"),
        "prime_reinsertion_outputs_as_passwords": reinsertion_password_results,
        "phase1_form_answer": safe_oracle(b"theflowerblossomsthroughwhatseemstobeaconcretesurface"),
        "phase2_answer_causality": safe_oracle(b"causality"),
        "rabbit_url_answer": safe_oracle(b"gsmg.io/theseedisplanted"),
    }

    report = {
        "status": "STRUCTURE_REPRODUCED",
        "oracle_results": oracle_results,
        "cosmic_blob_length": len(cosmic),
        "cosmic_blob_salt_hex": cosmic[8:16].hex() if cosmic[:8] == b"Salted__" else None,
        "image_size": list(image.size),
        "red_divider": {"rgb": list(RED), "y_start": red_start, "height_px": len(red_rows), "width_px": 1048},
        "grid_color_counts": {str(k): v for k, v in color_counts.items()},
        "offwhite_cell": {"row_zero_based": 7, "col_zero_based": 4, "flat_position_1based": 103, "zeroed": True},
        "matrix_shape": [15, 14],
        "grid_sum_before_zeroing": base_total_unzeroed,
        "grid_sum_after_zeroing": base_total_zeroed,
        "red_row_sum": 28,
        "augmented_sum": sum(flat),
        "augmented_sum_is_prime": 919 in primes_upto(919),
        "prime_count": len(prime_positions),
        "prime_positions_1based": prime_positions,
        "prime_selected_nibbles": selected,
        "prime_selected_23_bytes_hex": payload.hex(),
        "prime_selected_ascii_backslashreplace": payload.decode("ascii", errors="backslashreplace"),
        "prime_selected_sha256": hashlib.sha256(payload).hexdigest(),
        "offwhite_selected_at_prime_position_103": 103 in prime_positions and selected[prime_positions.index(103)] == "0",
        "red_row_prime_positions": [p for p in prime_positions if 197 <= p <= 210],
        "red_row_prime_values": [flat[p - 1] for p in prime_positions if 197 <= p <= 210],
        "row_sums": row_sums,
        "column_sums": col_sums,
        "matrixsumlist_row_then_column_with_red_row": matrixsumlist,
        "original_grid_row_sums": original_row_sums,
        "original_grid_column_sums": original_column_sums,
        "original_grid_matrixsumlist_rows_then_columns": matrixsumlist_rc,
        "original_grid_matrixsumlist_columns_then_rows": matrixsumlist_cr,
        "original_grid_matrixsumlist_prime_positions_1based": matrix_prime_positions,
        "original_grid_matrixsumlist_prime_sums_rows_then_columns": prime_sums_rc,
        "original_grid_matrixsumlist_prime_sums_columns_then_rows": prime_sums_cr,
        "matrixsumlist_with_single_red_value_2_rows_then_columns": matrixsum_rc_red,
        "matrixsumlist_with_single_red_value_2_columns_then_rows": matrixsum_cr_red,
        "matrixsumlist_with_single_red_value_2_prime_positions_1based": prime_positions_29,
        "matrixsumlist_with_single_red_value_2_prime_sums_rows_then_columns": prime_sums_rc_red,
        "matrixsumlist_with_single_red_value_2_prime_sums_columns_then_rows": prime_sums_cr_red,
        "architect_index_919_excerpt": architect[919:999],
    }
    out = Path(__file__).with_name("redline_prime_report.json")
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
