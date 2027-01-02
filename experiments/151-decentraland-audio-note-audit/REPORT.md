# Experiment 151 — original Decentraland audio and the NOTE hint

Date: 2027-01-02  
Status: **PREREGISTERED; awaiting execution**  
Puzzle status: **NOT SOLVED**

## New clue

The 2026-07-12 official hint screenshot in the original Naddiseo repository reads: “My close friends have the best chance of solving it (a few tried). But they don't have the skills some of you do. NOTE: that is a hint.” This is new evidence to consider alongside the 2020-02-20 Decentraland hint, which directs solvers to interact with the question-mark object at coordinates (-41,-17) and hear hissing/white noise.

The original Decentraland asset is `decentraland-assets/puzzlepiece.mp3`. The original notebook's existing analysis inverts the right channel's phase, sums it with the left channel, and reads a spectrogram payload `48 41 53 48 54 48 45 54 45 58 54` = `HASHTHETEXT`. That published result is a control, not the intended answer to the new NOTE hint.

## Hypothesis

“NOTE” may refer to musical notes hidden in the original audio, beyond the previously extracted `HASHTHETEXT` marker. “Close friends” may be an allusion to close pitch relationships or intervals, but that interpretation is explicitly unconfirmed.

## Frozen test

- Checkout the exact original repository commit `9e61693404ef74e8e681598116d371924f399ffa`.
- Verify the MP3's Git blob SHA `5103e8f1d4b378a646548156ba23ed523b23e5a9` and file size 212,031 bytes.
- Decode to stereo PCM at 44.1 kHz.
- Analyze left, right, sum, and difference channels separately.
- Record RMS, mean, variance, spectral centroid, dominant spectral peaks, and framewise top pitch candidates.
- Only report stable note runs persisting for at least three consecutive 250 ms frames. No arbitrary pitch quantization, note-to-letter substitution, or password guess is allowed.
- Reproduce the notebook's published `HASHTHETEXT` payload as a positive control.

## Interpretation

A stable sequence of musical pitches would justify a second-stage note transcription. Isolated FFT peaks in broadband noise are not sufficient evidence of a musical note or a key.
