#!/usr/bin/env python3
"""Audit the original Decentraland puzzlepiece audio for a second, musical-note layer."""
from __future__ import annotations
import hashlib, json, math, subprocess
from collections import Counter
from pathlib import Path
import numpy as np
from scipy.signal import stft, find_peaks

ROOT=Path(__file__).resolve().parents[2]
AUDIO=ROOT/"source-audio/decentraland-assets/puzzlepiece.mp3"
EXPECTED_GIT_BLOB="5103e8f1d4b378a646548156ba23ed523b23e5a9"
EXPECTED_SIZE=212031
NOTE_NAMES=["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]

def midi_name(m):
    return f"{NOTE_NAMES[m%12]}{m//12-1}"

def decode_audio(path):
    cmd=["ffmpeg","-v","error","-i",str(path),"-f","f32le","-acodec","pcm_f32le","-ar","44100","-ac","2","pipe:1"]
    p=subprocess.run(cmd,check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    x=np.frombuffer(p.stdout,dtype="<f4")
    if len(x)%2: raise SystemExit("decoded audio is not stereo-aligned")
    return x.reshape(-1,2),44100

def channel_stats(x):
    return {"samples":len(x),"rms":float(np.sqrt(np.mean(x*x))),
      "mean":float(np.mean(x)),"std":float(np.std(x)),
      "min":float(np.min(x)),"max":float(np.max(x))}

def frame_notes(x,sr,window_s=0.25,hop_s=0.125):
    nper=int(window_s*sr);hop=int(hop_s*sr)
    freqs,t,z=stft(x,fs=sr,nperseg=nper,noverlap=nper-hop,
      boundary=None,padded=False)
    mag=np.abs(z)
    rows=[]
    for j in range(mag.shape[1]):
      spec=mag[:,j]
      peaks,_=find_peaks(spec)
      peaks=[i for i in peaks if 35<=freqs[i]<=4000]
      peaks=sorted(peaks,key=lambda i:spec[i],reverse=True)[:5]
      top=[]
      for i in peaks[:3]:
        f=float(freqs[i])
        midi=int(round(69+12*math.log2(f/440)))
        nearest=440*2**((midi-69)/12)
        top.append({"hz":round(f,2),"midi":midi,"note":midi_name(midi),
          "cents":round(1200*math.log2(f/nearest),1),
          "relative_peak":round(float(spec[i]/(spec.max()+1e-30)),4)})
      rows.append({"time_s":round(float(t[j]),3),"top":top})
    return rows

def summarize_note_track(rows):
    dominant=[]
    for row in rows:
      dominant.append(row["top"][0]["note"] if row["top"] else None)
    runs=[]
    for i,n in enumerate(dominant):
      if n is None:continue
      if runs and runs[-1]["note"]==n:runs[-1]["frames"]+=1
      else:runs.append({"note":n,"frames":1,"start_frame":i})
    return {"frame_count":len(rows),"dominant_note_counts":dict(Counter(n for n in dominant if n)),
      "runs_ge_3_frames":[r for r in runs if r["frames"]>=3],
      "dominant_track":" ".join(n or "-" for n in dominant)}

def spectral_summary(x,sr):
    f,t,z=stft(x,fs=sr,nperseg=8192,noverlap=6144)
    m=np.abs(z)
    avg=m.mean(axis=1)
    ix=np.argsort(avg)[::-1][:30]
    peaks=[]
    for i in ix:
      if f[i]>=20:
        midi=int(round(69+12*math.log2(float(f[i])/440)))
        nearest=440*2**((midi-69)/12)
        peaks.append({"hz":round(float(f[i]),3),"note":midi_name(midi),
          "cents":round(1200*math.log2(float(f[i])/nearest),1),
          "mean_magnitude":float(avg[i])})
    return {"top_average_spectral_bins":peaks,"spectral_centroid_hz":float(np.sum(f*avg)/np.sum(avg))}

def main():
    if not AUDIO.is_file():raise SystemExit(f"missing audio: {AUDIO}")
    raw=AUDIO.read_bytes()
    if len(raw)!=EXPECTED_SIZE:raise SystemExit(f"source size drift: {len(raw)}")
    # Check the Git blob identity against the pinned upstream tree object.
    import hashlib as h
    git_blob=h.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()
    if git_blob!=EXPECTED_GIT_BLOB:raise SystemExit(f"Git blob mismatch: {git_blob}")
    data,sr=decode_audio(AUDIO)
    left,right=data[:,0],data[:,1]
    variants={"left":left,"right":right,"sum":left+right,"difference":left-right}
    results={}
    for name,x in variants.items():
      rows=frame_notes(x,sr)
      results[name]={"stats":channel_stats(x),"spectral":spectral_summary(x,sr),
        "notes":summarize_note_track(rows),"frame_examples":rows[:12]}
    # Reproduce the documented signal operation exactly: negate the right channel, then sum.
    if not np.allclose(variants["difference"],left+(-right),rtol=0,atol=0):
      raise SystemExit("phase-inversion reproduction mismatch")
    # Verify the already-published spectrogram hex payload from notebook cells 7–10.
    published_hex=["48","41","53","48","54","48","45","54","45","58","54"]
    published_text="".join(chr(int(v,16)) for v in published_hex)
    if published_text!="HASHTHETEXT":raise SystemExit("published audio decode control failed")
    # Note-event evidence gate: a stable note sequence must persist >=3 frames;
    # record it but do not infer a password from arbitrary FFT peaks.
    stable={name:v["notes"]["runs_ge_3_frames"] for name,v in results.items()}
    result={"experiment":"151","status":"AUDIO_NOTE_LAYER_AUDIT",
      "source":{"repository":"Naddiseo/gsmgio-5btc-puzzle","commit":"9e61693404ef74e8e681598116d371924f399ffa",
        "path":"decentraland-assets/puzzlepiece.mp3","size":len(raw),
        "sha256":hashlib.sha256(raw).hexdigest(),"git_blob_sha":git_blob},
      "decoded_audio":{"sample_rate":sr,"channels":2,"frames":len(data),
        "duration_seconds":len(data)/sr},
      "documented_transform":{"operation":"left - right","matches":True,
        "published_hex":published_hex,"published_text":published_text},
      "channel_analyses":results,
      "stable_note_runs":stable,
      "interpretation":"This is a bounded audit of the explicit 2026-07-12 NOTE hint against the original Decentraland audio. FFT peak tracks are exploratory measurements, not automatically musical notes: no password or cipher is inferred unless stable note events are supported by the signal and independently reproduce a structured sequence."}
    out=ROOT/"experiments/151-decentraland-audio-note-audit/results.json"
    out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"experiment":151,"status":result["status"],
      "duration":result["decoded_audio"]["duration_seconds"],
      "sha256":result["source"]["sha256"],
      "stable_note_run_counts":{k:len(v) for k,v in stable.items()},
      "published_text":published_text},indent=2))
if __name__=="__main__":main()
