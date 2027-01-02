"""Execute the colour-stream runtime candidate bank through the canonical dual-prize gate.

Run from the repository root:
    python -m puzle.gsmgio-5btc-puzzle-master.solver.colour_stream_dual_gate
(The package name contains a hyphen, so use the documented script invocation below.)
    python puzle/gsmgio-5btc-puzzle-master/solver/colour_stream_dual_gate.py

This script deliberately does not broaden the 40-preimage family. It reproduces
color_stream_password_audit.py exactly, then routes SHA256(password) digests
through solver.targets.gate_scalar, which checks Half and Better Half. The
pinned upstream solver is vendored under vendor/combined-puzzle at runtime.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys

from PIL import Image

# Support direct execution from the repository root while preserving package imports.
ROOT = Path(__file__).resolve().parents[2]
SOLVER_ROOT = ROOT / "vendor" / "combined-puzzle" / "puzle" / "gsmgio-5btc-puzzle-master"
if str(SOLVER_ROOT) not in sys.path:
    sys.path.insert(0, str(SOLVER_ROOT))

from solver import targets
BLUE = (63, 72, 204)
YELLOW = (255, 242, 0)


def _spiral_positions(size: int) -> list[tuple[int, int]]:
    top = left = 0
    bottom = right = size - 1
    output: list[tuple[int, int]] = []
    while left <= right and top <= bottom:
        for row in range(top, bottom + 1):
            output.append((row, left))
        left += 1
        for column in range(left, right + 1):
            output.append((bottom, column))
        bottom -= 1
        if left <= right:
            for row in range(bottom, top - 1, -1):
                output.append((row, right))
            right -= 1
        if top <= bottom:
            for column in range(right, left - 1, -1):
                output.append((top, column))
            top += 1
    return output
from solver.secp256k1_verify import hash160, scalar_multiply


IMAGE = SOLVER_ROOT / "puzzle.png"
RESULT = Path(__file__).with_name("colour_stream_dual_gate_results.json")


def _positive_control() -> dict[str, object]:
    """Prove the same canonical point gate recognises both serialization forms."""
    x, y = scalar_multiply(1)
    uncompressed = b"\x04" + x.to_bytes(32, "big") + y.to_bytes(32, "big")
    compressed = bytes([2 + (y & 1)]) + x.to_bytes(32, "big")
    hit = targets.gate_point(
        x,
        y,
        half_public=uncompressed,
        half_h160=hash160(uncompressed),
        better_h160=hash160(compressed),
    )
    if hit is None:
        raise AssertionError("synthetic dual-target positive control did not match")
    if hit.get("half_exact_public_key") is not True:
        raise AssertionError("synthetic Half exact-point control failed")
    if hit.get("half_hash160") != ["uncompressed"]:
        raise AssertionError("synthetic Half uncompressed HASH160 control failed")
    if hit.get("better_hash160") != ["compressed"]:
        raise AssertionError("synthetic Better Half compressed HASH160 control failed")
    return {
        "scalar": "1",
        "half_uncompressed": hit["half_hash160"],
        "better_compressed": hit["better_hash160"],
        "half_exact_public_key": hit["half_exact_public_key"],
        "passed": True,
    }


def _preimages() -> tuple[dict[bytes, set[str]], list[dict[str, object]]]:
    with Image.open(IMAGE) as source:
        image = source.convert("RGB")
    if image.width != 1048 or image.height < image.width:
        raise ValueError(f"unexpected puzzle image dimensions: {image.size}")
    grid = [
        [
            image.getpixel(
                (
                    int((column + 0.5) * image.width / 14),
                    int((row + 0.5) * image.width / 14),
                )
            )
            for column in range(14)
        ]
        for row in range(14)
    ]
    routes = {
        "row-major": [(row, column) for row in range(14) for column in range(14)],
        "authenticated-spiral": _spiral_positions(14),
    }
    values: dict[bytes, set[str]] = {}

    def add(label: str, value: bytes) -> None:
        values.setdefault(value, set()).add(label)

    route_records = []
    for route, order in routes.items():
        colors = [
            grid[row][column]
            for row, column in order
            if grid[row][column] in (BLUE, YELLOW)
        ]
        if len(colors) != 24:
            raise ValueError(f"{route}: expected 24 colour cells, got {len(colors)}")
        for reverse_name, sequence in (
            ("forward", colors),
            ("reverse", list(reversed(colors))),
        ):
            for blue_bit in (0, 1):
                bits = "".join(
                    str(blue_bit if color == BLUE else 1 - blue_bit)
                    for color in sequence
                )
                packed = int(bits, 2).to_bytes(3, "big")
                add(f"{route}/{reverse_name}/bits-blue{blue_bit}/packed", packed)
                add(f"{route}/{reverse_name}/bits-blue{blue_bit}/text", bits.encode("ascii"))
                add(f"{route}/{reverse_name}/bits-blue{blue_bit}/hex-text", packed.hex().encode("ascii"))
            counts = [15 if color == BLUE else 9 for color in sequence]
            nibbles = bytes.fromhex("".join(format(value, "x") for value in counts))
            add(f"{route}/{reverse_name}/count-nibbles/packed", nibbles)
            add(f"{route}/{reverse_name}/count-nibbles/hex-text", nibbles.hex().encode("ascii"))
            add(f"{route}/{reverse_name}/count-decimal", "".join(map(str, counts)).encode("ascii"))
            letters = "".join("o" if color == BLUE else "i" for color in sequence).encode("ascii")
            add(f"{route}/{reverse_name}/count-a1z26", letters)
        route_records.append({"route": route, "color_count": len(colors)})
    if len(values) != 40:
        raise ValueError(f"expected 40 unique preimages, reproduced {len(values)}")
    return values, route_records


def run() -> dict[str, object]:
    # Canonical constants and address checks are validated before any negative result.
    target_self_check = targets.self_check()
    positive_control = _positive_control()
    preimages, route_records = _preimages()

    scalar_labels: dict[int, set[str]] = {}
    derivation_count = 0
    f73d92_derivations = 0
    for preimage, labels in preimages.items():
        forms = (
            ("raw", preimage),
            ("sha256-lowerhex", hashlib.sha256(preimage).hexdigest().encode("ascii")),
            ("sha256-digest", hashlib.sha256(preimage).digest()),
        )
        for form, password in forms:
            digest = hashlib.sha256(password).digest()
            scalar = int.from_bytes(digest, "big") % targets.N
            derivation_count += 1
            if preimage.hex() == "f73d92":
                f73d92_derivations += 1
            if scalar:
                scalar_labels.setdefault(scalar, set()).update(
                    f"{label}/{form}" for label in labels
                )

    matches = []
    for scalar, labels in sorted(scalar_labels.items()):
        hit = targets.gate_scalar(scalar)
        if hit is not None:
            matches.append(
                {
                    "scalar": f"{scalar:064x}",
                    "labels": sorted(labels),
                    "gate": hit,
                }
            )

    result = {
        "schema": "colour-stream-runtime-canonical-dual-prize-gate-v1",
        "source_generator": "color_stream_password_audit.py",
        "target_gate": "solver.targets.gate_scalar / gate_point",
        "targets": {
            "half": target_self_check["half"]["address"],
            "better_half": target_self_check["better_half"]["address"],
        },
        "routes": route_records,
        "unique_preimages": len(preimages),
        "derivations_before_scalar_dedup": derivation_count,
        "unique_nonzero_scalars": len(scalar_labels),
        "f73d92_derivations": f73d92_derivations,
        "positive_control": positive_control,
        "matches": matches,
        "status": "MATCH" if matches else "NO_MATCH_IN_ENUMERATED_COLOUR_STREAM_FAMILY",
        "scope_note": (
            "Only the exact 40-preimage, three-password-form family in the pinned "
            "colour-stream generator is tested. This is not a general impossibility result."
        ),
    }
    RESULT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return result


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
