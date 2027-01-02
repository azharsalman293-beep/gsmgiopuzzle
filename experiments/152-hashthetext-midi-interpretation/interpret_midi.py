#!/usr/bin/env python3
"""Interpret the exact 11-byte HASHTHETEXT spectrogram payload as MIDI notes."""
from __future__ import annotations
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
HEX_BYTES=["48","41","53","48","54","48","45","54","45","58","54"]
NOTE_NAMES=["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]
MAJOR_SCALE={0:1,2:2,4:3,5:4,7:5,9:6,11:7}

def midi_name(n):
    return f"{NOTE_NAMES[n%12]}{n//12-1}"

def main():
    raw=bytes.fromhex("".join(HEX_BYTES))
    if raw.decode("ascii")!="HASHTHETEXT":raise SystemExit("ASCII positive control failed")
    midi=list(raw)
    names=[midi_name(n) for n in midi]
    pitch_classes=[n%12 for n in midi]
    intervals=[midi[i]-midi[i-1] for i in range(1,len(midi))]
    pc_intervals=[(pitch_classes[i]-pitch_classes[i-1])%12 for i in range(1,len(midi))]
    degrees=[MAJOR_SCALE.get(p) for p in pitch_classes]
    if any(d is None for d in degrees):raise SystemExit("C-major membership control failed")
    # Test only standard, transposition-invariant note relationships and the C-major
    # diatonic degrees suggested by the exact MIDI values. No arbitrary key search.
    degree_differences=[degrees[i]-degrees[i-1] for i in range(1,len(degrees))]
    note_letters=[NOTE_NAMES[n%12] for n in midi]
    result={"experiment":"152","status":"MIDI_NOTE_INTERPRETATION_CANDIDATE",
      "source":{"original_payload_hex":HEX_BYTES,"decoded_ascii":"HASHTHETEXT",
        "source":"Naddiseo/gsmgio-5btc-puzzle/decentraland.ipynb cells 7–10"},
      "midi_interpretation":{"midi_values":midi,"note_names_with_octaves":names,
        "note_letters":note_letters,"pitch_classes_0_to_11":pitch_classes,
        "semitone_intervals":intervals,"pitch_class_intervals_mod12":pc_intervals,
        "c_major_scale_degrees":degrees,"degree_intervals":degree_differences,
        "sequence":" ".join(names)},
      "controls":{"payload_decodes_to_HASHTHETEXT":True,
        "all_values_valid_midi_notes":all(0<=n<=127 for n in midi),
        "all_pitch_classes_in_C_major":all(p in MAJOR_SCALE for p in pitch_classes)},
      "interpretation":"The exact bytes used to spell HASHTHETEXT also form valid MIDI note numbers, all within the C-major pitch classes. The resulting sequence is C5 F4 B5 C5 C6 C5 A4 C6 A4 E6 C6. This is a clue-consistent alternative reading prompted by the explicit NOTE hint, but no plaintext, password, or key is derived. All notes belonging to C major may be meaningful or may be a consequence of the selected byte values; independent confirmation is still required."}
    out=ROOT/"experiments/152-hashthetext-midi-interpretation/results.json"
    out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"experiment":152,"status":result["status"],
      "ascii":result["source"]["decoded_ascii"],"midi_notes":result["midi_interpretation"]["sequence"],
      "pitch_classes":pitch_classes,"c_major_degrees":degrees,
      "intervals":intervals},indent=2))
if __name__=="__main__":main()
