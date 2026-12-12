#!/usr/bin/env python3
"""Verify MegNIST BIDS metadata, HF derivatives, and paper-repo artifacts remotely.

usage: meg_verify.py results/inventory.json > results/reference_verify.json
Uses only Python standard library + public HTTPS requests (no bulk download).
"""
import ast
import concurrent.futures as cf
import io
import json
import math
import pickle
import statistics
import struct
import sys
import urllib.request
import zipfile
from collections import Counter

HF_RAW = "https://huggingface.co/datasets/pnpl/MegNIST/raw/main"
PAPER_RAW = "https://raw.githubusercontent.com/neural-processing-lab/megnist-paper/main"

SESSIONS = ["1", "2", "3", "4"]
RUNS = ["1", "2", "3"]


def get_text(url):
    with urllib.request.urlopen(url, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def get_bytes(url):
    with urllib.request.urlopen(url, timeout=30) as r:
        return r.read()


def read_npy_bytes(b):
    """Parse a NumPy .npy payload without requiring numpy."""
    ver = b[6:8]
    if ver[0] == 1:
        hlen = struct.unpack("<H", b[8:10])[0]
        hdr_start = 10
    else:
        hlen = struct.unpack("<I", b[8:12])[0]
        hdr_start = 12
    hdr = ast.literal_eval(b[hdr_start : hdr_start + hlen].decode("latin1").strip())
    data = b[hdr_start + hlen :]
    descr = hdr["descr"]
    shape = hdr["shape"]
    fmt_map = {"<f8": "d", "<f4": "f", "<i8": "q", "<i4": "i", "|b1": "?"}
    if descr not in fmt_map:
        return shape, descr, None
    n = 1
    for s in shape:
        n *= s
    fmt = "<" + fmt_map[descr] * n
    vals = struct.unpack(fmt, data[: struct.calcsize(fmt)])
    return shape, descr, vals


def verify_run(ses, run):
    """Verify BIDS metadata, bad channels, channels, headpos, and event timings for one run."""
    meg_json = json.loads(
        get_text(f"{HF_RAW}/sub-0/ses-{ses}/meg/sub-0_ses-{ses}_task-MegNIST_run-{run}_meg.json")
    )
    bad_ch = json.loads(
        get_text(
            f"{HF_RAW}/derivatives/preproc/sub-0/ses-{ses}/meg/sub-0_ses-{ses}_task-MegNIST_run-{run}_bad_channels.json"
        )
    )
    ev_lines = get_text(
        f"{HF_RAW}/sub-0/ses-{ses}/meg/sub-0_ses-{ses}_task-MegNIST_run-{run}_events.tsv"
    ).splitlines()
    ch_lines = get_text(
        f"{HF_RAW}/sub-0/ses-{ses}/meg/sub-0_ses-{ses}_task-MegNIST_run-{run}_channels.tsv"
    ).splitlines()
    hp_lines = get_text(
        f"{HF_RAW}/derivatives/preproc/headpos/sub-0_ses-{ses}_task-MegNIST_run-{run}.csv"
    ).splitlines()

    ev_rows = [ln.split("\t") for ln in ev_lines[1:] if ln.strip()]
    ev_counts = Counter(r[2] for r in ev_rows if len(r) >= 3)

    # Check stimulus-to-rest intervals (paper states 750 ms digit + 750 ms rest)
    digit_to_next_anomalies = []
    trial_idx = 0
    for idx, r in enumerate(ev_rows[:-1]):
        tt = r[2]
        if tt.startswith("digit/") or tt == "button":
            gap = round(float(ev_rows[idx + 1][0]) - float(r[0]), 3)
            if abs(gap - 0.75) > 0.02:
                digit_to_next_anomalies.append(
                    {"trial_index": trial_idx, "trial_type": tt, "gap_s": gap}
                )
            trial_idx += 1

    ch_rows = [ln.split("\t") for ln in ch_lines[1:] if ln.strip()]
    ch_types = Counter(r[1] for r in ch_rows if len(r) >= 2)

    return {
        "session": ses,
        "run": run,
        "recording_duration_s": meg_json.get("RecordingDuration"),
        "sampling_frequency_hz": meg_json.get("SamplingFrequency"),
        "power_line_hz": meg_json.get("PowerLineFrequency"),
        "head_coil_frequencies_hz": meg_json.get("HeadCoilFrequency"),
        "meg_channels": meg_json.get("MEGChannelCount"),
        "eog_channels": meg_json.get("EOGChannelCount"),
        "ecg_channels": meg_json.get("ECGChannelCount"),
        "emg_channels": meg_json.get("EMGChannelCount"),
        "trigger_channels": meg_json.get("TriggerChannelCount"),
        "channel_tsv_total": len(ch_rows),
        "channel_tsv_types": dict(sorted(ch_types.items())),
        "bad_channels": bad_ch,
        "event_counts": dict(sorted(ev_counts.items())),
        "digit_trial_count": sum(v for k, v in ev_counts.items() if k.startswith("digit/")),
        "button_trial_count": ev_counts.get("button", 0),
        "stimulus_to_next_anomalies": digit_to_next_anomalies,
        "headpos_rows": len(hp_lines) - 1,
    }


def summarize_inventory(inv):
    """Group HF files by top-level category and spot extra/unexpected entries."""
    files = inv["files"]
    categories = Counter()
    bytes_by_cat = Counter()
    apple_double = []
    models = []
    serialised = []

    for f in files:
        p = f["path"]
        sz = f["size"]
        if "/._" in p or p.startswith("._"):
            apple_double.append(f)
        if p.startswith("derivatives/models/"):
            models.append(f)
        if p.startswith("derivatives/serialised/"):
            serialised.append(f)
        top = p.split("/")[0] if "/" in p else "root"
        if p.startswith("derivatives/"):
            parts = p.split("/")
            top = "/".join(parts[:2])
        categories[top] += 1
        bytes_by_cat[top] += sz

    return {
        "total_files": inv["total_files"],
        "total_bytes": inv["total_bytes"],
        "total_gb": round(inv["total_bytes"] / 1e9, 3),
        "total_gib": round(inv["total_bytes"] / (1024**3), 3),
        "file_counts_by_group": dict(sorted(categories.items())),
        "bytes_by_group": dict(sorted(bytes_by_cat.items())),
        "apple_double_files": apple_double,
        "model_checkpoints": models,
        "serialised_files": serialised,
    }


def verify_paper_artifacts():
    """Inspect all_architectures.pkl and results/pfi.npz from megnist-paper."""
    arch = pickle.loads(get_bytes(f"{PAPER_RAW}/results/all_architectures.pkl"))
    arch_summary = {}
    for h in arch["architectures"]:
        tr = arch["train_accuracies"][h]
        va = arch["val_accuracies"][h]
        te = arch["test_accuracies"][h]
        arch_summary[str(h)] = {
            "n_train": len(tr),
            "n_val": len(va),
            "n_test": len(te),
            "train_mean": round(sum(tr) / len(tr), 4),
            "val_mean": round(sum(va) / len(va), 4),
            "val_pstdev": round(statistics.pstdev(va), 4),
            "val_stdev": round(statistics.stdev(va), 4),
            "test_mean": round(sum(te) / len(te), 4),
            "test_pstdev": round(statistics.pstdev(te), 4),
            "test_stdev": round(statistics.stdev(te), 4),
            "val_values": va,
            "test_values": te,
        }

    z = zipfile.ZipFile(io.BytesIO(get_bytes(f"{PAPER_RAW}/results/pfi.npz")))
    pfi_info = {}
    for name in z.namelist():
        shape, descr, vals = read_npy_bytes(z.read(name))
        entry = {"shape": list(shape), "dtype": descr}
        if vals is not None:
            if len(vals) <= 5:
                entry["values"] = list(vals)
            else:
                entry["min"] = float(min(vals))
                entry["max"] = float(max(vals))
                entry["first"] = float(vals[0])
                entry["last"] = float(vals[-1])
        pfi_info[name.removesuffix(".npy")] = entry

    return {
        "all_architectures": {
            "architectures": arch["architectures"],
            "seeds": arch["seeds"],
            "best_architecture": arch["best_architecture"],
            "best_seed": arch["best_seed"],
            "selected_val_acc": arch["selected_val_acc"],
            "selected_test_acc": arch["selected_test_acc"],
            "by_hidden_size": arch_summary,
        },
        "pfi_npz": pfi_info,
    }


def main():
    if len(sys.argv) < 2:
        print("usage: meg_verify.py results/inventory.json", file=sys.stderr)
        sys.exit(2)

    with open(sys.argv[1], "r", encoding="utf-8-sig") as f:
        inv = json.load(f)

    dataset_desc = json.loads(get_text(f"{HF_RAW}/dataset_description.json"))
    participants_tsv = get_text(f"{HF_RAW}/participants.tsv").strip().splitlines()
    sensor_xyz = json.loads(get_text(f"{HF_RAW}/derivatives/neo/sensor_xyz.json"))

    jobs = [(s, r) for s in SESSIONS for r in RUNS]
    runs_out = []
    with cf.ThreadPoolExecutor(6) as ex:
        for res in ex.map(lambda sr: verify_run(*sr), jobs):
            runs_out.append(res)

    paper_artifacts = verify_paper_artifacts()

    out = {
        "inventory_summary": summarize_inventory(inv),
        "dataset_description": dataset_desc,
        "participants_tsv": participants_tsv,
        "sensor_xyz_count": len(sensor_xyz),
        "runs": runs_out,
        "paper_artifacts": paper_artifacts,
    }
    json.dump(out, sys.stdout, indent=2)


if __name__ == "__main__":
    main()
