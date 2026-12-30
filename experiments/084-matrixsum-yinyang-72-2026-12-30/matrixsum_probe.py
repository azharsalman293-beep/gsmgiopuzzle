"""Reproduce the 14x14 matrix sums, prime-index zeroing, and 72-char Architect window."""
from __future__ import annotations
import base64, hashlib, json, math, re, sys
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments/074-oracle-recheck-2026-11-29/scripts"))
import oracle_verified as O
TARGETS = {
    "1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe": "prize-main",
    "17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa": "prize-halving",
    "1NULY7DhzuNvSDtPkFzNo6oRTZQWBqXNE9": "third-door",
}
PRIMES = {2, 3, 5, 7}
NOTEBOOK = ROOT / "raw/github/Naddiseo-gsmgio-5btc-puzzle/working/phase0.ipynb"
ARCHITECT = ROOT / "experiments/069-prime-balance-2026-10-13/architect.bin"
def extract_matrix():
    nb = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    source = "".join(nb["cells"][2]["source"])
    match = re.search(r"lines\s*=\s*'''(.*?)'''", source, re.S)
    if not match:
        raise AssertionError("could not locate original 14x14 transcription")
    lines = match.group(1).strip().splitlines()
    if len(lines) != 14 or any(len(line) != 14 for line in lines):
        raise AssertionError("source grid is not 14x14")
    matrix = [[1 if ch in "1b" else 0 for ch in line] for line in lines]
    if any(ch not in "01by" for line in lines for ch in line):
        raise AssertionError("unexpected source grid symbol")
    rows = [sum(row) for row in matrix]
    cols = [sum(matrix[r][c] for r in range(14)) for c in range(14)]
    return matrix, rows, cols
def zero_prime_slots(values):
    return [0 if i + 1 in PRIMES else value for i, value in enumerate(values)]
def candidate_texts(rows, cols, window):
    rz, cz = zero_prime_slots(rows), zero_prime_slots(cols)
    rd = [v for i, v in enumerate(rows, 1) if i not in PRIMES]
    cd = [v for i, v in enumerate(cols, 1) if i not in PRIMES]
    r, c = "".join(map(str, rows)), "".join(map(str, cols))
    rz_s, cz_s = "".join(map(str, rz)), "".join(map(str, cz))
    rd_s, cd_s = "".join(map(str, rd)), "".join(map(str, cd))
    a1 = lambda values: "".join(chr(64 + v) if 1 <= v <= 26 else "_" for v in values)
    zero_positions = {2, 3, 5, 7}
    window_zero_positions = "".join("0" if i + 1 in zero_positions else ch for i, ch in enumerate(window))
    window_delete_positions = "".join(ch for i, ch in enumerate(window, 1) if i not in zero_positions)
    window_nul_positions = "".join("\0" if i + 1 in zero_positions else ch for i, ch in enumerate(window))
    window_zero_prime_letters = "".join("0" if ch in "BCEG" else ch for ch in window)
    window_delete_prime_letters = "".join(ch for ch in window if ch not in "BCEG")
    return {
        "architect_last72_before_TAKE": window,
        "architect_last72_zero_prime_positions": window_zero_positions,
        "architect_last72_delete_prime_positions": window_delete_positions,
        "architect_last72_nul_prime_positions": window_nul_positions,
        "architect_last72_zero_prime_letters_BCEG": window_zero_prime_letters,
        "architect_last72_delete_prime_letters_BCEG": window_delete_prime_letters,
        "row_sums_digits": r,
        "column_sums_digits": c,
        "row_sums_zero_prime_slots": rz_s,
        "column_sums_zero_prime_slots": cz_s,
        "row_sums_delete_prime_slots": rd_s,
        "column_sums_delete_prime_slots": cd_s,
        "rows_then_columns": r + c,
        "columns_then_rows": c + r,
        "zeroed_rows_then_columns": rz_s + cz_s,
        "zeroed_columns_then_rows": cz_s + rz_s,
        "deleted_rows_then_columns": rd_s + cd_s,
        "deleted_columns_then_rows": cd_s + rd_s,
        "row_sums_csv": ",".join(map(str, rows)),
        "column_sums_csv": ",".join(map(str, cols)),
        "row_sums_A1Z26_zero_as_separator": a1(rows),
        "column_sums_A1Z26_zero_as_separator": a1(cols),
        "zeroed_rows_A1Z26_zero_as_separator": a1(rz),
        "zeroed_columns_A1Z26_zero_as_separator": a1(cz),
        "zeroed_rows_csv": ",".join(map(str, rz)),
        "zeroed_columns_csv": ",".join(map(str, cz)),
        "window_then_zeroed_rows_then_columns": window + rz_s + cz_s,
        "zeroed_rows_then_window_then_zeroed_columns": rz_s + window + cz_s,
        "zeroed_columns_then_window_then_zeroed_rows": cz_s + window + rz_s,
    }

def evp(password, salt, digest_name):
    generated, block = b"", b""
    while len(generated) < 48:
        block = hashlib.new(digest_name, block + password + salt).digest()
        generated += block
    return generated[:32], generated[32:48]

def decrypt_salted(blob, password, digest_name):
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    if blob[:8] != b"Salted__" or len(blob) <= 16 or (len(blob) - 16) % 16:
        raise ValueError("malformed Salted__ envelope")
    key, iv = evp(password, blob[8:16], digest_name)
    dec = Cipher(algorithms.AES(key), modes.CBC(iv)).decryptor()
    padded = dec.update(blob[16:]) + dec.finalize()
    pad = padded[-1]
    if not 1 <= pad <= 16 or padded[-pad:] != bytes([pad]) * pad:
        return None
    return padded[:-pad]

def load_primary_blobs():
    html = (ROOT / "raw/web/live/salphaseion/response.bin").read_text(encoding="utf-8")
    match = re.search(r"<textarea[^>]*>(.*?)</textarea>", html, re.S)
    if not match:
        raise AssertionError("missing primary SalPhaseIon textarea")
    compact = "".join(match.group(1).split())
    small = base64.b64decode(compact[895:959] + compact[999:1063], validate=True)
    p32 = base64.b64decode(
        "U2FsdGVkX1+0Wl49gnWTyiimluu7V3+vl7st0gUt9sWDzNLxDmlPMsDSiuW2a46z"
        "gKlIi8aaqY5gpJPPEzW1n9n3/26qs4zstWtPKF8Zs/BTNN4IiEh4qu18mdC0NAv4",
        validate=True,
    )
    assert len(small) == len(p32) == 96
    assert small[8:16].hex() == "3ab585348552415d"
    assert p32[8:16].hex() == "b45a5e3d827593ca"
    return {"small": small, "p32": p32}

def aes_roundtrip_control():
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    password, salt = b"known-answer-control", b"12345678"
    plaintext = b"GSMG verified EVP AES control"
    pad = 16 - len(plaintext) % 16
    padded = plaintext + bytes([pad]) * pad
    key, iv = evp(password, salt, "sha256")
    enc = Cipher(algorithms.AES(key), modes.CBC(iv)).encryptor()
    blob = b"Salted__" + salt + enc.update(padded) + enc.finalize()
    return decrypt_salted(blob, password, "sha256") == plaintext

def plaintext_readings(plain):
    readings = {}
    if len(plain) == 32:
        readings["raw32"] = plain
    if len(plain) >= 32:
        readings["first32"] = plain[:32]
        readings["last32"] = plain[-32:]
    readings["sha256-plaintext"] = hashlib.sha256(plain).digest()
    if len(plain) >= 64:
        readings["sha256-first64"] = hashlib.sha256(plain[:64]).digest()
    return readings


BIFID_ALPHABET = "ABCDEFGHIKLMNOPQRSTUVWXYZ"

def bifid_decode(text, key, period):
    # Standard 5x5 Bifid convention merges J into I.
    text = text.upper().replace("J", "I")
    key = key.upper()
    square = key + "".join(ch for ch in BIFID_ALPHABET if ch not in key)
    invalid = sorted(set(text) - set(square))
    if len(square) != 25 or len(set(square)) != 25 or invalid:
        raise ValueError(f"input/key outside the 5x5 Bifid alphabet: invalid={invalid}, square_len={len(square)}, unique={len(set(square))}")
    out = []
    for start in range(0, len(text), period):
        block = text[start:start + period]
        flat = [coordinate for ch in block for coordinate in divmod(square.index(ch), 5)]
        n = len(block)
        out.extend(square[5 * flat[i] + flat[n+i]] for i in range(n))
    return "".join(out)

def common_english_ngrams(text):
    grams = ("THE", "AND", "ING", "ION", "YOU", "THA", "ENT", "HER",
             "ERE", "FOR", "TER", "HAT", "TIO", "ATI", "PUZ", "KEY",
             "BTC", "SEE", "PRI", "ATE")
    return {g: text.count(g) for g in grams if text.count(g)}


def polyalpha_decode(text, key, mode):
    text = re.sub(r"[^A-Z]", "", text.upper())
    key = re.sub(r"[^A-Z]", "", key.upper())
    if not key:
        raise ValueError("empty polyalphabetic key")
    out = []
    for i, ch in enumerate(text):
        c, k = ord(ch) - 65, ord(key[i % len(key)]) - 65
        value = (c - k) % 26 if mode == "vigenere" else (k - c) % 26
        out.append(chr(value + 65))
    return "".join(out)

def polyalpha_encode(text, key, mode):
    text = re.sub(r"[^A-Z]", "", text.upper())
    key = re.sub(r"[^A-Z]", "", key.upper())
    out = []
    for i, ch in enumerate(text):
        p, k = ord(ch) - 65, ord(key[i % len(key)]) - 65
        value = (p + k) % 26 if mode == "vigenere" else (k - p) % 26
        out.append(chr(value + 65))
    return "".join(out)


def matrix_caesar(text, row_shifts, col_shifts, mode, sign):
    out = []
    for i, ch in enumerate(text):
        row, col = divmod(i, 14)
        if mode == "row":
            shift = row_shifts[row]
        elif mode == "column":
            shift = col_shifts[col]
        elif mode == "row_plus_column":
            shift = row_shifts[row] + col_shifts[col]
        elif mode == "row_minus_column":
            shift = row_shifts[row] - col_shifts[col]
        else:
            raise ValueError("unknown matrix shift mode")
        if "A" <= ch <= "Z":
            out.append(chr((ord(ch) - 65 + sign * shift) % 26 + 65))
        else:
            out.append(ch)
    return "".join(out)

def main():
    matrix, rows, cols = extract_matrix()
    architect = ARCHITECT.read_text(encoding="ascii").strip()
    assert architect[472:489] == "TAKETHEPRIVATEKEY"
    window = architect[400:472]
    private_window = architect[407:479]
    assert len(window) == len(private_window) == 72
    assert architect[479:489] == "PRIVATEKEY"
    rz, cz = zero_prime_slots(rows), zero_prime_slots(cols)
    assert "".join(map(str, rows)) == "610876654997879"
    assert "".join(map(str, cols)) == "8108108736759668"
    assert sum(rows) == sum(cols) == 101
    assert sum(rz) == sum(cz) == 72
    assert sum(rows[i-1] for i in PRIMES) == 29
    assert sum(cols[i-1] for i in PRIMES) == 29
    selected = {i - 1 for i in PRIMES}
    overlap_ones = sum(matrix[r][c] for r in selected for c in selected)
    exclusive_row_ones = sum(rows[i-1] for i in PRIMES) - overlap_ones
    exclusive_col_ones = sum(cols[i-1] for i in PRIMES) - overlap_ones
    balance_num = sum(math.comb(40, k) ** 2 * math.comb(116, 101 - 2*k)
                      for k in range(41) if 0 <= 101 - 2*k <= 116)
    balance_den = math.comb(196, 101)
    balance_probability = balance_num / balance_den
    vectors = O.self_check()
    assert vectors["all_pass"]
    k1 = O.addresses_from_material((1).to_bytes(32, "big"))
    assert k1["compressed"] == O.K1_ADDRESS_COMPRESSED
    assert k1["uncompressed"] == O.K1_ADDRESS_UNCOMPRESSED
    forms = candidate_texts(rows, cols, window)
    # Apply the original 14x14 row-major 1/0 mask to the final 196
    # Architect characters before TAKE THE PRIVATE KEY.
    mask = [value for row in matrix for value in row]
    mask_window = architect[276:472]
    assert len(mask) == len(mask_window) == 196
    one_stream = "".join(ch for ch, bit in zip(mask_window, mask) if bit == 1)
    zero_stream = "".join(ch for ch, bit in zip(mask_window, mask) if bit == 0)
    a1sum = lambda text: sum(ord(ch) - 64 for ch in text if "A" <= ch <= "Z")
    assert len(one_stream) == 101 and len(zero_stream) == 95
    one_sum, zero_sum = a1sum(one_stream), a1sum(zero_stream)
    prime_row_records = [
        {"cell": i, "row": i // 14 + 1, "column": i % 14 + 1,
         "letter": mask_window[i], "bit": mask[i]}
        for i in range(196) if i // 14 + 1 in PRIMES
    ]
    prime_column_records = [
        {"cell": i, "row": i // 14 + 1, "column": i % 14 + 1,
         "letter": mask_window[i], "bit": mask[i]}
        for i in range(196) if i % 14 + 1 in PRIMES
    ]
    def split_axis(records):
        one_text = "".join(x["letter"] for x in records if x["bit"] == 1)
        zero_text = "".join(x["letter"] for x in records if x["bit"] == 0)
        one_sum_axis, zero_sum_axis = a1sum(one_text), a1sum(zero_text)
        difference_axis = zero_sum_axis - one_sum_axis
        balance_letter = chr(64 + difference_axis) if 1 <= difference_axis <= 26 else None
        zero_balance_positions = [
            {"row": x["row"], "column": x["column"], "cell_index_zero_based": x["cell"],
             "letter": x["letter"], "bit": x["bit"]}
            for x in records if x["bit"] == 0 and x["letter"] == balance_letter
        ] if balance_letter else []
        return {
            "one_length": len(one_text), "zero_length": len(zero_text),
            "one_text": one_text, "zero_text": zero_text,
            "one_a1z26": one_sum_axis, "zero_a1z26": zero_sum_axis,
            "zero_minus_one_difference": difference_axis,
            "difference_as_A1Z26_letter": balance_letter,
            "zero_stream_occurrences_of_difference_letter": zero_balance_positions,
            "one_prime_basics": dict(Counter(x for x in one_text if x in "BCEG")),
            "zero_prime_basics": dict(Counter(x for x in zero_text if x in "BCEG")),
            "one_sha256": hashlib.sha256(one_text.encode()).hexdigest(),
            "zero_sha256": hashlib.sha256(zero_text.encode()).hexdigest(),
        }
    prime_axes = {
        "prime_rows": split_axis(prime_row_records),
        "prime_columns": split_axis(prime_column_records),
    }
    subset_specs = {
        "all_cells": lambda x: True,
        "prime_rows": lambda x: x["row"] in PRIMES,
        "nonprime_rows": lambda x: x["row"] not in PRIMES,
        "prime_columns": lambda x: x["column"] in PRIMES,
        "nonprime_columns": lambda x: x["column"] not in PRIMES,
        "prime_intersections": lambda x: x["row"] in PRIMES and x["column"] in PRIMES,
        "prime_row_or_column": lambda x: x["row"] in PRIMES or x["column"] in PRIMES,
        "nonprime_row_and_column": lambda x: x["row"] not in PRIMES and x["column"] not in PRIMES,
    }
    subset_balance_census = {}
    for subset_name, predicate in subset_specs.items():
        subset = [x for x in prime_row_records + [
            {"cell": i, "row": i // 14 + 1, "column": i % 14 + 1,
             "letter": mask_window[i], "bit": mask[i]}
            for i in range(196) if i // 14 + 1 not in PRIMES
        ] if predicate(x)]
        one_subset = [x for x in subset if x["bit"] == 1]
        zero_subset = [x for x in subset if x["bit"] == 0]
        one_total = sum(ord(x["letter"]) - 64 for x in one_subset if "A" <= x["letter"] <= "Z")
        zero_total = sum(ord(x["letter"]) - 64 for x in zero_subset if "A" <= x["letter"] <= "Z")
        difference = zero_total - one_total
        balance_letter = chr(64 + abs(difference)) if 1 <= abs(difference) <= 26 else None
        target_stream = zero_subset if difference > 0 else one_subset
        occurrences = [
            {"row": x["row"], "column": x["column"], "cell_index_zero_based": x["cell"],
             "letter": x["letter"]}
            for x in target_stream if balance_letter and x["letter"] == balance_letter
        ]
        subset_balance_census[subset_name] = {
            "cell_count": len(subset),
            "one_count": len(one_subset), "zero_count": len(zero_subset),
            "one_a1z26": one_total, "zero_a1z26": zero_total,
            "zero_minus_one_difference": difference,
            "difference_letter": balance_letter,
            "matching_occurrences_in_larger_sum_stream": occurrences,
        }
    prime_intersections = []
    for row_index in sorted(PRIMES):
        for col_index in sorted(PRIMES):
            cell_index = (row_index - 1) * 14 + (col_index - 1)
            bit = mask[cell_index]
            letter = mask_window[cell_index]
            prime_intersections.append({
                "row": row_index, "column": col_index,
                "cell_index_zero_based": cell_index,
                "bit": bit, "stream": "one" if bit else "zero",
                "letter": letter, "a1z26": ord(letter) - 64,
                "prime_basic_letter": letter in "BCEG",
            })
    zero_prime_hits = [x for x in prime_intersections
                       if x["stream"] == "zero" and x["prime_basic_letter"]]
    one_prime_hits = [x for x in prime_intersections
                      if x["stream"] == "one" and x["prime_basic_letter"]]
    assert len(zero_prime_hits) == 1
    zero_hit = zero_prime_hits[0]
    assert (zero_hit["row"], zero_hit["column"], zero_hit["letter"],
            zero_hit["a1z26"]) == (3, 3, "C", 3)
    zero_stream_index = sum(1 for bit in mask[:zero_hit["cell_index_zero_based"]] if bit == 0)
    zeroed_zero_chars = list(zero_stream)
    zeroed_zero_chars[zero_stream_index] = "0"
    zero_stream_zeroed = "".join(zeroed_zero_chars)
    zeroed_nul_chars = list(zero_stream)
    zeroed_nul_chars[zero_stream_index] = "\0"
    zero_stream_nul = "".join(zeroed_nul_chars)
    zero_stream_deleted = zero_stream[:zero_stream_index] + zero_stream[zero_stream_index + 1:]
    one_records = [{"cell": i, "letter": mask_window[i]} for i, bit in enumerate(mask) if bit == 1]
    zero_records = [{"cell": i, "letter": mask_window[i]} for i, bit in enumerate(mask) if bit == 0]
    surplus_records = []
    prime_column_counts = {}
    for col_index in sorted(PRIMES):
        one_col = [x for x in one_records if x["cell"] % 14 + 1 == col_index and x["letter"] in "BCEG"]
        zero_col = [x for x in zero_records if x["cell"] % 14 + 1 == col_index and x["letter"] in "BCEG"]
        one_counts = Counter(x["letter"] for x in one_col)
        zero_counts = Counter(x["letter"] for x in zero_col)
        prime_column_counts[str(col_index)] = {
            "one": dict(one_counts), "zero": dict(zero_counts),
            "one_count": len(one_col), "zero_count": len(zero_col),
            "count_difference": len(one_col) - len(zero_col),
        }
        if len(one_col) > len(zero_col):
            for letter in "BCEG":
                extra = max(0, one_counts[letter] - zero_counts[letter])
                surplus_records.extend([x for x in one_col if x["letter"] == letter][:extra])
    surplus_records.sort(key=lambda x: x["cell"])
    surplus_letters = "".join(x["letter"] for x in surplus_records)
    assert surplus_letters == "EBEEE" or Counter(surplus_letters) == Counter("BEEEE")
    assert len(surplus_records) == 5
    surplus_cells = {x["cell"] for x in surplus_records}
    one_stream_96 = "".join(x["letter"] for x in one_records if x["cell"] not in surplus_cells)
    moved_B = next(x for x in surplus_records if x["letter"] == "B")
    zero_insert_position = sum(1 for x in zero_records if x["cell"] < moved_B["cell"])
    zero_stream_96 = zero_stream[:zero_insert_position] + "B" + zero_stream[zero_insert_position:]
    zero_stream_96_Czero = zero_stream_zeroed[:zero_insert_position] + "B" + zero_stream_zeroed[zero_insert_position:]
    assert len(one_stream_96) == len(zero_stream_96) == len(zero_stream_96_Czero) == 96
    mask_window_zeroed = mask_window[:zero_hit["cell_index_zero_based"]] + "0" + mask_window[zero_hit["cell_index_zero_based"] + 1:]
    mask_window_nul = mask_window[:zero_hit["cell_index_zero_based"]] + "\0" + mask_window[zero_hit["cell_index_zero_based"] + 1:]
    mask_window_deleted = mask_window[:zero_hit["cell_index_zero_based"]] + mask_window[zero_hit["cell_index_zero_based"] + 1:]
    assert one_sum == 1231 and zero_sum == 1234
    assert a1sum(zero_stream_zeroed) == a1sum(zero_stream_deleted) == 1231
    forms.update({
        "mask_one_stream_101": one_stream,
        "mask_zero_stream_95": zero_stream,
        "mask_zero_stream_C_to_ascii0": zero_stream_zeroed,
        "mask_zero_stream_C_to_NUL": zero_stream_nul,
        "mask_zero_stream_C_deleted": zero_stream_deleted,
        "one_stream_96_after_BEEEE_removal": one_stream_96,
        "zero_stream_96_after_B_reinsertion": zero_stream_96,
        "one96_then_zero96": one_stream_96 + zero_stream_96_Czero,
        "zero96_then_one96": zero_stream_96_Czero + one_stream_96,
        "excess_prime_basics_BEEEE": "BEEEE",
        "excess_prime_basics_numeric": "25555",
        "mask_window_196_original": mask_window,
        "mask_window_196_C_to_ascii0": mask_window_zeroed,
        "mask_window_196_C_to_NUL": mask_window_nul,
        "mask_window_196_C_deleted": mask_window_deleted,
        "mask_one_then_zero_stream_C_to_ascii0": one_stream + zero_stream_zeroed,
        "mask_zero_stream_C_to_ascii0_then_one": zero_stream_zeroed + one_stream,
        "mask_one_then_zero_stream_C_deleted": one_stream + zero_stream_deleted,
        "mask_zero_stream_C_deleted_then_one": zero_stream_deleted + one_stream,
    })
    prime_positions = {2, 3, 5, 7}
    forms.update({
        "architect_last72_before_PRIVATEKEY": private_window,
        "architect_last72_before_PRIVATEKEY_zero_prime_positions": "".join(
            "0" if i + 1 in prime_positions else ch for i, ch in enumerate(private_window)
        ),
        "architect_last72_before_PRIVATEKEY_delete_prime_positions": "".join(
            ch for i, ch in enumerate(private_window, 1) if i not in prime_positions
        ),
        "architect_last72_before_PRIVATEKEY_nul_prime_positions": "".join(
            "\0" if i + 1 in prime_positions else ch for i, ch in enumerate(private_window)
        ),
        "architect_last72_before_PRIVATEKEY_zero_prime_letters_BCEG": "".join(
            "0" if ch in "BCEG" else ch for ch in private_window
        ),
        "architect_last72_before_PRIVATEKEY_delete_prime_letters_BCEG": "".join(
            ch for ch in private_window if ch not in "BCEG"
        ),
    })
    records, hits = [], []
    for label, text in forms.items():
        material = text.encode("ascii")
        digest = hashlib.sha256(material).digest()
        for derivation, scalar_bytes in (
            ("sha256", digest),
            ("double-sha256", hashlib.sha256(digest).digest()),
        ):
            valid = O.is_valid_scalar(scalar_bytes)
            found = []
            if valid:
                addresses = O.addresses_from_material(scalar_bytes)
                found = [
                    {"kind": TARGETS[address], "address": address,
                     "serialization": serialization}
                    for serialization, address in addresses.items()
                    if address in TARGETS
                ]
            record = {
                "label": label,
                "derivation": derivation,
                "material_sha256": hashlib.sha256(material).hexdigest(),
                "scalar_sha256": hashlib.sha256(scalar_bytes).hexdigest(),
                "valid_scalar": valid,
                "hits": found,
            }
            records.append(record)
            hits.extend(found)
    # The same explicitly listed preimages are also tested as bounded AES passwords.
    # Address derivation for any 32-byte reading goes only through oracle_verified.
    blobs = load_primary_blobs()
    aes_controls = {"synthetic_EVP_AES_roundtrip": aes_roundtrip_control()}
    assert all(aes_controls.values())
    aes_records, aes_hits = [], []
    aes_attempts = 0
    for label, text in forms.items():
        material = text.encode("ascii")
        digest = hashlib.sha256(material).digest()
        passwords = {
            "direct": material,
            "sha256-hex": digest.hex().encode("ascii"),
            "sha256-raw": digest,
        }
        for password_form, password in passwords.items():
            for blob_name, blob in blobs.items():
                for kdf in ("sha256", "md5"):
                    aes_attempts += 1
                    plain = decrypt_salted(blob, password, kdf)
                    if plain is None:
                        continue
                    record = {
                        "label": label,
                        "password_form": password_form,
                        "blob": blob_name,
                        "kdf": kdf,
                        "plaintext_length": len(plain),
                        "plaintext_sha256": hashlib.sha256(plain).hexdigest(),
                        "printable_ratio": sum(32 <= b <= 126 for b in plain) / len(plain) if plain else 0.0,
                        "address_readings": [],
                    }
                    for reading_name, scalar_bytes in plaintext_readings(plain).items():
                        if not O.is_valid_scalar(scalar_bytes):
                            continue
                        addresses = O.addresses_from_material(scalar_bytes)
                        for serialization, address in addresses.items():
                            if address in TARGETS:
                                hit = {
                                    "label": label,
                                    "password_form": password_form,
                                    "blob": blob_name,
                                    "kdf": kdf,
                                    "reading": reading_name,
                                    "kind": TARGETS[address],
                                    "address": address,
                                    "serialization": serialization,
                                }
                                record["address_readings"].append(hit)
                                aes_hits.append(hit)
                    aes_records.append(record)

    salphaseion_html = (ROOT / "raw/web/live/salphaseion/response.bin").read_text(encoding="utf-8")
    salphaseion_textarea = re.search(r"<textarea[^>]*>(.*?)</textarea>", salphaseion_html, re.S)
    if not salphaseion_textarea:
        raise AssertionError("missing SalPhaseIon textarea for Bifid control")
    salphaseion_compact = "".join(salphaseion_textarea.group(1).split()).upper()
    known_bifid_tail = salphaseion_compact[195:765]
    bifid_positive_control = bifid_decode(known_bifid_tail, "DBIFHCEGA", len(known_bifid_tail))
    assert len(known_bifid_tail) == 570 and bifid_positive_control.startswith("BTCSEED")

    matrix_shift_records, matrix_shift_hits = [], []
    matrix_shift_inputs = {
        "before_TAKE_196": mask_window,
    }
    for input_label, source_text in matrix_shift_inputs.items():
        for zero_primes_flag, row_values, col_values in (
            (False, rows, cols),
            (True, rz, cz),
        ):
            for mode in ("row", "column", "row_plus_column", "row_minus_column"):
                for sign in (-1, 1):
                    decoded = matrix_caesar(source_text, row_values, col_values, mode, sign)
                    readings = {
                        "sha256-decoded": hashlib.sha256(decoded.encode()).digest(),
                        "double-sha256-decoded": hashlib.sha256(hashlib.sha256(decoded.encode()).digest()).digest(),
                    }
                    record = {
                        "input": input_label,
                        "zero_prime_slots": zero_primes_flag,
                        "mode": mode,
                        "sign": sign,
                        "decoded_sha256": hashlib.sha256(decoded.encode()).hexdigest(),
                        "decoded_text": decoded,
                        "common_english_ngrams": common_english_ngrams(decoded),
                        "address_hits": [],
                    }
                    for reading_name, material in readings.items():
                        if not O.is_valid_scalar(material):
                            continue
                        for serialization, address in O.addresses_from_material(material).items():
                            if address in TARGETS:
                                hit = {
                                    "input": input_label, "zero_prime_slots": zero_primes_flag,
                                    "mode": mode, "sign": sign, "reading": reading_name,
                                    "kind": TARGETS[address], "address": address,
                                    "serialization": serialization,
                                }
                                record["address_hits"].append(hit)
                                matrix_shift_hits.append(hit)
                    matrix_shift_records.append(record)

    polyalpha_control_plain = "ATTACKATDAWN"
    polyalpha_controls = {}
    for mode in ("vigenere", "beaufort"):
        key = "BEEEE"
        encrypted = polyalpha_encode(polyalpha_control_plain, key, mode)
        polyalpha_controls[mode] = polyalpha_decode(encrypted, key, mode) == polyalpha_control_plain
    assert all(polyalpha_controls.values())

    cipher_inputs = {
        "architect_window_196": mask_window,
        "architect_window_196_Czero": mask_window_zeroed,
        "one_stream_101": one_stream,
        "zero_stream_95": zero_stream,
        "one_stream_96_after_BEEEE_removal": one_stream_96,
        "zero_stream_96_after_B_reinsertion": zero_stream_96,
    }
    row_sum_key = "".join(chr(64 + value) for value in rows)
    col_sum_key = "".join(chr(64 + value) for value in cols)
    row_sum_key_prime_zero = "".join("A" if i + 1 in PRIMES else chr(64 + value) for i, value in enumerate(rows))
    col_sum_key_prime_zero = "".join("A" if i + 1 in PRIMES else chr(64 + value) for i, value in enumerate(cols))
    polyalpha_keys = [
        "BEEEE", "THEMATRIXHASYOU",
        row_sum_key, col_sum_key,
        row_sum_key_prime_zero, col_sum_key_prime_zero,
        row_sum_key + col_sum_key, col_sum_key + row_sum_key,
    ]
    polyalpha_records, polyalpha_hits = [], []
    for input_label, ciphertext in cipher_inputs.items():
        normalized = re.sub(r"[^A-Z]", "", ciphertext.upper())
        for key in polyalpha_keys:
            for mode in ("vigenere", "beaufort"):
                for reverse in (False, True):
                    source = normalized[::-1] if reverse else normalized
                    decoded = polyalpha_decode(source, key, mode)
                    readings = {
                        "sha256-decoded": hashlib.sha256(decoded.encode()).digest(),
                        "double-sha256-decoded": hashlib.sha256(hashlib.sha256(decoded.encode()).digest()).digest(),
                    }
                    if len(decoded) >= 32:
                        readings["first32-decoded"] = decoded[:32].encode()
                        readings["last32-decoded"] = decoded[-32:].encode()
                    record = {
                        "input": input_label, "key": key, "mode": mode,
                        "reverse_input": reverse, "decoded_length": len(decoded),
                        "decoded_sha256": hashlib.sha256(decoded.encode()).hexdigest(),
                        "common_english_ngrams": common_english_ngrams(decoded),
                        "address_hits": [],
                    }
                    for reading_name, material in readings.items():
                        if len(material) != 32 or not O.is_valid_scalar(material):
                            continue
                        for serialization, address in O.addresses_from_material(material).items():
                            if address in TARGETS:
                                hit = {
                                    "input": input_label, "key": key, "mode": mode,
                                    "reverse_input": reverse, "reading": reading_name,
                                    "kind": TARGETS[address], "address": address,
                                    "serialization": serialization,
                                }
                                record["address_hits"].append(hit)
                                polyalpha_hits.append(hit)
                    polyalpha_records.append(record)

    bifid_inputs_raw = {
        "one_stream_96_after_BEEEE_removal": one_stream_96,
        "zero_stream_96_after_B_reinsertion": zero_stream_96,
    }
    bifid_inputs = {
        label: re.sub(r"[^A-Z]", "", value.upper())
        for label, value in bifid_inputs_raw.items()
    }
    bifid_input_metadata = {
        label: {
            "raw_length": len(value),
            "letters_only_length": len(bifid_inputs[label]),
            "removed_nonletters": len(value) - len(bifid_inputs[label]),
            "nonletters": sorted(set(value.upper()) - set("ABCDEFGHIJKLMNOPQRSTUVWXYZ")),
        }
        for label, value in bifid_inputs_raw.items()
    }
    bifid_keys = ["DBIFHCEGA", "ECGAHBDIF"]
    bifid_periods = [7, 13, 16, 23, 96]
    bifid_records, bifid_hits = [], []
    for input_label, ciphertext in bifid_inputs.items():
        for key_order in bifid_keys:
            for period in bifid_periods:
                decoded = bifid_decode(ciphertext, key_order, period)
                readings = {
                    "sha256-decoded": hashlib.sha256(decoded.encode()).digest(),
                    "double-sha256-decoded": hashlib.sha256(hashlib.sha256(decoded.encode()).digest()).digest(),
                }
                if len(decoded) == 32:
                    readings["raw32-decoded"] = decoded.encode()
                if len(decoded) >= 32:
                    readings["first32-decoded"] = decoded[:32].encode()
                    readings["last32-decoded"] = decoded[-32:].encode()
                if re.fullmatch(r"[0-9A-Fa-f]{64}", decoded):
                    readings["hex64-decoded"] = bytes.fromhex(decoded)
                record = {
                    "input": input_label,
                    "input_metadata": bifid_input_metadata[input_label],
                    "key_order": key_order,
                    "period": period,
                    "decoded_length": len(decoded),
                    "input_J_count": ciphertext.count("J"),
                    "decoded_sha256": hashlib.sha256(decoded.encode()).hexdigest(),
                    "common_english_ngrams": common_english_ngrams(decoded),
                    "address_hits": [],
                }
                for reading_name, material in readings.items():
                    if len(material) != 32 or not O.is_valid_scalar(material):
                        continue
                    for serialization, address in O.addresses_from_material(material).items():
                        if address in TARGETS:
                            hit = {
                                "input": input_label, "key_order": key_order,
                                "period": period, "reading": reading_name,
                                "kind": TARGETS[address], "address": address,
                                "serialization": serialization,
                            }
                            record["address_hits"].append(hit)
                            bifid_hits.append(hit)
                bifid_records.append(record)

    report = {
        "experiment": "matrixsum-yinyang-72-2026-12-30",
        "source_notebook_sha256": hashlib.sha256(NOTEBOOK.read_bytes()).hexdigest(),
        "architect_sha256": hashlib.sha256(architect.encode()).hexdigest(),
        "grid": {
            "shape": [14, 14],
            "row_sum_digits": "".join(map(str, rows)),
            "column_sum_digits": "".join(map(str, cols)),
            "row_sums": rows,
            "column_sums": cols,
            "total_ones": sum(rows),
            "prime_positions_one_based": sorted(PRIMES),
            "prime_slot_row_sum": sum(rows[i-1] for i in PRIMES),
            "prime_slot_column_sum": sum(cols[i-1] for i in PRIMES),
            "row_sum_after_zeroing": sum(rz),
            "column_sum_after_zeroing": sum(cz),
            "prime_row_column_overlap_ones": overlap_ones,
            "prime_rows_only_ones": exclusive_row_ones,
            "prime_columns_only_ones": exclusive_col_ones,
            "uniform_fixed_101_ones_null": {
                "model": "uniformly place 101 ones among 196 cells; compare counts in the 40 prime-row-only cells and 40 prime-column-only cells",
                "exact_probability_equal": f"{balance_num}/{balance_den}",
                "probability_equal": balance_probability,
            },
        },
        "prime_basic_transfer": {
            "prime_columns_one_based": sorted(PRIMES),
            "prime_column_counts": prime_column_counts,
            "surplus_letters_in_row_major_order": surplus_letters,
            "surplus_letter_multiset": dict(Counter(surplus_letters)),
            "surplus_cells": [
                {"row": x["cell"] // 14 + 1, "column": x["cell"] % 14 + 1,
                 "cell_index_zero_based": x["cell"], "letter": x["letter"]}
                for x in surplus_records
            ],
            "moved_B_cell": {
                "row": moved_B["cell"] // 14 + 1,
                "column": moved_B["cell"] % 14 + 1,
                "cell_index_zero_based": moved_B["cell"],
                "zero_stream_insert_position": zero_insert_position,
            },
            "one_stream_length_after_removal": len(one_stream_96),
            "zero_stream_length_after_B_reinsertion": len(zero_stream_96),
            "one_stream_96_a1z26_sum": a1sum(one_stream_96),
            "zero_stream_96_a1z26_sum": a1sum(zero_stream_96),
            "zero_stream_96_Czero_a1z26_sum": a1sum(zero_stream_96_Czero),
            "one_stream_96_sha256": hashlib.sha256(one_stream_96.encode()).hexdigest(),
            "zero_stream_96_sha256": hashlib.sha256(zero_stream_96.encode()).hexdigest(),
            "zero_stream_96_Czero_sha256": hashlib.sha256(zero_stream_96_Czero.encode()).hexdigest(),
        },
        "prime_axes": prime_axes,
        "subset_balance_census": subset_balance_census,
        "mask_split": {
            "source_window_start": 276,
            "source_window_end_exclusive": 472,
            "source_window_length": len(mask_window),
            "source_window_ends_at": "TAKETHEPRIVATEKEY",
            "mask_order": "row-major",
            "mask_mapping": "black+blue=1; white+yellow=0",
            "one_stream_length": len(one_stream),
            "zero_stream_length": len(zero_stream),
            "one_stream_a1z26_sum": one_sum,
            "zero_stream_a1z26_sum_before_zero": zero_sum,
            "difference_before_zero": zero_sum - one_sum,
            "prime_row_column_indices_one_based": sorted(PRIMES),
            "prime_intersections": prime_intersections,
            "prime_basic_letters_in_one_stream_intersections": one_prime_hits,
            "prime_basic_letters_in_zero_stream_intersections": zero_prime_hits,
            "zero_stream_position_zero_based": zero_stream_index,
            "source_window_zero_position_zero_based": zero_hit["cell_index_zero_based"],
            "source_window_zeroed_sha256": hashlib.sha256(mask_window_zeroed.encode()).hexdigest(),
            "source_window_nul_sha256": hashlib.sha256(mask_window_nul.encode()).hexdigest(),
            "source_window_deleted_sha256": hashlib.sha256(mask_window_deleted.encode()).hexdigest(),
            "zeroed_character": "C",
            "zeroed_character_a1z26": 3,
            "zero_stream_a1z26_sum_after_zero": a1sum(zero_stream_zeroed),
            "balanced_pair_after_zero": [a1sum(one_stream), a1sum(zero_stream_zeroed)],
            "one_stream_sha256": hashlib.sha256(one_stream.encode()).hexdigest(),
            "zero_stream_sha256": hashlib.sha256(zero_stream.encode()).hexdigest(),
            "zero_stream_zeroed_sha256": hashlib.sha256(zero_stream_zeroed.encode()).hexdigest(),
        },
        "architect_window": {
            "before_TAKE": {
            "start_offset": 400,
            "end_offset_exclusive": 472,
            "length": len(window),
            "ends_at": "TAKETHEPRIVATEKEY",
            "window_sha256": hashlib.sha256(window.encode()).hexdigest(),
            },
            "before_PRIVATEKEY": {
                "start_offset": 407,
                "end_offset_exclusive": 479,
                "length": len(private_window),
                "ends_at": "PRIVATEKEY",
                "window_sha256": hashlib.sha256(private_window.encode()).hexdigest(),
            },
        },
        "controls": {
            "source_grid_is_14x14": len(matrix) == 14 and all(len(x) == 14 for x in matrix),
            "published_row_list_reproduced": "".join(map(str, rows)) == "610876654997879",
            "published_column_list_reproduced": "".join(map(str, cols)) == "8108108736759668",
            "both_pre_zero_totals_equal_101": sum(rows) == sum(cols) == 101,
            "both_prime_slot_sums_equal_29": sum(rows[i-1] for i in PRIMES) == sum(cols[i-1] for i in PRIMES) == 29,
            "both_post_zero_totals_equal_72": sum(rz) == sum(cz) == 72,
            "mask_split_length_196": len(mask_window) == 196,
            "mask_split_ones101_zeros95": len(one_stream) == 101 and len(zero_stream) == 95,
            "mask_split_a1z26_1231_1234": one_sum == 1231 and zero_sum == 1234,
            "unique_zero_stream_prime_intersection_C": len(zero_prime_hits) == 1 and zero_hit["row"] == 3 and zero_hit["column"] == 3 and zero_hit["letter"] == "C",
            "known_Bifid_decode_control_BTCSEED": bifid_positive_control.startswith("BTCSEED"),
            "yin_yang_after_zeroing_C": a1sum(one_stream) == a1sum(zero_stream_zeroed) == 1231,
            "prime_column_surplus_is_five": len(surplus_records) == 5,
            "prime_column_surplus_multiset_is_BEEEE": Counter(surplus_letters) == Counter("BEEEE"),
            "one_for_one_four_for_one_stream_lengths_96": len(one_stream_96) == len(zero_stream_96) == 96,
            "architect_window_length_72": len(window) == 72,
            "architect_choice_boundary": architect[472:489] == "TAKETHEPRIVATEKEY",
            "oracle_self_check": vectors["all_pass"],
            "k1_positive_control": True,
        },
        "candidate_forms": list(forms),
        "candidate_count": len(records),
        "hits": hits,
        "matrix_caesar": {
            "trial_count": len(matrix_shift_records),
            "hits": matrix_shift_hits,
            "best_ngrams": [{"mode":x["mode"],"sign":x["sign"],"zero_prime_slots":x["zero_prime_slots"],"ngrams":x["common_english_ngrams"]} for x in matrix_shift_records if x["common_english_ngrams"]],
            "records": matrix_shift_records,
        },
        "polyalphabetic": {
            "controls": polyalpha_controls,
            "inputs": list(cipher_inputs),
            "keys": polyalpha_keys,
            "row_sum_key": row_sum_key,
            "column_sum_key": col_sum_key,
            "row_sum_key_prime_zero": row_sum_key_prime_zero,
            "column_sum_key_prime_zero": col_sum_key_prime_zero,
            "trial_count": len(polyalpha_records),
            "hits": polyalpha_hits,
            "records": polyalpha_records,
        },
        "bifid": {
            "positive_control": {"known_tail_length": len(known_bifid_tail), "decoded_prefix": bifid_positive_control[:7], "passed": bifid_positive_control.startswith("BTCSEED")},
            "inputs": bifid_input_metadata,
            "key_orders": bifid_keys,
            "periods": bifid_periods,
            "trial_count": len(bifid_records),
            "hits": bifid_hits,
            "records": bifid_records,
        },
        "aes": {
            "blobs": {name: {"length": len(blob), "sha256": hashlib.sha256(blob).hexdigest(), "salt": blob[8:16].hex()} for name, blob in blobs.items()},
            "password_forms": ["direct", "sha256-hex", "sha256-raw"],
            "kdfs": ["sha256", "md5"],
            "declared_attempts": len(forms) * 3 * len(blobs) * 2,
            "executed_attempts": aes_attempts,
            "padding_events": len(aes_records),
            "controls": aes_controls,
            "hits": aes_hits,
            "records": aes_records,
        },
        "records": records,
        "interpretation_limit": "Tests only direct SHA256/double-SHA256 readings of the listed matrix-sum and 72-character window forms."
    }
    assert all(report["controls"].values()) and aes_attempts == len(forms) * 3 * len(blobs) * 2 and all(aes_controls.values())
    (HERE / "matrixsum_report.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"grid":report["grid"],"architect_window":report["architect_window"],"controls":report["controls"],"candidate_count":report["candidate_count"],"hits":report["hits"],"mask_split":report["mask_split"],"prime_basic_transfer":report["prime_basic_transfer"],"prime_axes":report["prime_axes"],"subset_balance_census":report["subset_balance_census"],"matrix_caesar": {"trial_count":len(matrix_shift_records),"hits":matrix_shift_hits,"best_ngrams":[{"mode":x["mode"],"sign":x["sign"],"zero_prime_slots":x["zero_prime_slots"],"ngrams":x["common_english_ngrams"],"decoded_text":x["decoded_text"]} for x in matrix_shift_records if x["common_english_ngrams"]]}, "polyalphabetic": {"trial_count":len(polyalpha_records),"hits":polyalpha_hits,"controls":polyalpha_controls,"best_ngrams":[{"input":x["input"],"key":x["key"],"mode":x["mode"],"reverse":x["reverse_input"],"ngrams":x["common_english_ngrams"]} for x in polyalpha_records if x["common_english_ngrams"]]}, "bifid": {"trial_count":len(bifid_records),"hits":bifid_hits,"best_ngrams":[{"input":x["input"],"key_order":x["key_order"],"period":x["period"],"ngrams":x["common_english_ngrams"]} for x in bifid_records if x["common_english_ngrams"]]}, "aes": {"attempts":aes_attempts,"padding_events":aes_records,"hits":aes_hits,"controls":aes_controls}},indent=2))
if __name__ == "__main__":
    main()
