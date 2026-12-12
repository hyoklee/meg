# Concept: event timing and trial counts

Source: all 12 `sub-0/ses-*/meg/*_events.tsv` files checked by
[../src/ref/meg_verify.py](../src/ref/meg_verify.py) →
[../results/reference_verify.json](../results/reference_verify.json).

## Verified counts

Every one of the 12 runs contains:
- **1,000 digit trials** (`100` each for `digit/zero` through `digit/nine`),
  giving 12,000 digit trials total (1,200 per class).
- **10 catch trials** (`button`), inserted one per 100 digit trials.
- **1,010 `event/rest` markers** (one after every digit or catch stimulus).
- **Session boundary markers:** `event/instructions` appears 2 times in `run-1`
  and 1 time in `run-2` of every session; `event/thanks` appears 1 time in
  `run-3` of every session (no `event/instructions` in `run-3`).

## Stimulus-to-rest timing anomaly (I-6)

Paper §2.4 states each trial presents a digit for **750 ms** followed by a
fixation cross (`event/rest`) for **750 ms** (`1,500 ms` total), with a
self-timed break halfway through each run.

Checking `next_onset - stimulus_onset` across every trial in all 12 `events.tsv`
files shows:
- `1,008` of `1,010` trials per run have a `~0.750 s` stimulus-to-rest gap
  (with one catch trial in `ses-1 run-1`, `trial_index=63`, at `0.724 s`).
- In **every single run**, two trials consistently have a **0.396–0.544 s**
  stimulus-to-rest gap instead of `0.750 s`:
  - **`trial_index=0`** (the first trial after instructions/run start, ranging
    from `0.396 s` in `ses-3 run-3` to `0.540 s` in `ses-1 run-2`);
  - **`trial_index=505`** (the first trial after the halfway self-timed break,
    ranging from `0.448 s` in `ses-2 run-1` to `0.544 s` in `ses-1 run-2`).
- In `ses-4 run-3` (the test split), `trial_index=0` is a `button` catch trial
  (`onset=29.792 s`, `event/rest` at `30.276 s`, gap `0.484 s`).

Because epochs cover `[-50, 950)` ms relative to stimulus onset (`tmin=-0.05`,
`tmax=0.95`), a shorter stimulus display means the fixation cross (`event/rest`)
appears inside the nominal 750 ms digit window on those two trials per run.

Related: [source-bids-meg.md](source-bids-meg.md),
[concept-paper-vs-data.md](concept-paper-vs-data.md).
