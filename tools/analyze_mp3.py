"""Analyze MP3 files — parse metadata and generate waveform visualizations.

Uses pure-Python MP3 frame header parsing (no decode library needed),
plus matplotlib for waveform plots.
"""
import math
import os
import struct
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "tools" / "_analysis"
MP3_DIR = ROOT

# ── MP3 frame header parsing (pure Python) ──────────────────────────────

BITRATE_TABLE = {
    # MPEG1, Layer3
    (1, 1): [0, 32, 64, 96, 128, 160, 192, 224, 256, 288, 320, 352, 384, 416, 448],
}

SAMPLE_RATE_TABLE = {
    1: {0: 44100, 1: 48000, 2: 32000},
    2: {0: 22050, 1: 24000, 2: 16000},
}

SAMPLES_PER_FRAME = {1: 1152, 2: 576}


def find_id3_size(data):
    """Return ID3v2 tag size if present."""
    if len(data) < 10 or data[:3] != b"ID3":
        return 0
    size = 0
    for byte in data[6:10]:
        size = (size << 7) | byte
    return 10 + size


def parse_mp3(path):
    """Parse all valid MP3 frames and return metadata."""
    data = path.read_bytes()
    id3_offset = find_id3_size(data)
    pos = id3_offset
    file_size = len(data)

    frame_count = 0
    total_samples = 0
    sample_rate = 44100
    bitrate_kbps = 128
    mpeg_ver_key = 1
    first_frame_pos = None

    while pos < file_size - 4:
        if data[pos] != 0xFF:
            pos += 1
            continue
        if (data[pos + 1] & 0xE0) != 0xE0:
            pos += 1
            continue

        header = struct.unpack(">I", data[pos:pos + 4])[0]
        mpeg_ver = (header >> 19) & 0x3
        layer = (header >> 17) & 0x3
        bitrate_idx = (header >> 12) & 0xF
        sr_idx = (header >> 10) & 0x3
        padding = (header >> 9) & 0x1

        if layer != 1:  # Layer3
            pos += 1
            continue

        mpeg_ver_key = 1 if mpeg_ver == 3 else 2
        sr = SAMPLE_RATE_TABLE.get(mpeg_ver_key, {}).get(sr_idx)
        if sr is None:
            pos += 1
            continue

        br = BITRATE_TABLE.get((mpeg_ver_key, 1), [0] * 15)
        if bitrate_idx >= len(br) or br[bitrate_idx] == 0:
            pos += 1
            continue

        sample_rate = sr
        bitrate_kbps = br[bitrate_idx]
        spf = SAMPLES_PER_FRAME[mpeg_ver_key]
        frame_size = max(1, spf * bitrate_kbps * 1000 // (sample_rate * 8)) + padding

        if first_frame_pos is None:
            first_frame_pos = pos

        frame_count += 1
        total_samples += spf
        pos += frame_size

    duration = total_samples / sample_rate if sample_rate > 0 else (file_size * 8 / (bitrate_kbps * 1000))
    return {
        "frame_count": frame_count,
        "sample_rate": sample_rate,
        "bitrate_kbps": bitrate_kbps,
        "duration_sec": round(duration, 3),
        "file_size_kb": round(file_size / 1024, 1),
        "id3_offset": id3_offset,
        "has_id3": id3_offset > 0,
        "mpeg_version": "MPEG1" if mpeg_ver_key == 1 else "MPEG2/2.5",
    }


def compute_envelope(path):
    """Compute amplitude envelope from MP3 byte stream energy."""
    data = path.read_bytes()
    id3_offset = find_id3_size(data)
    audio_bytes = data[id3_offset:]

    # Take ~10000 sample points
    step = max(1, len(audio_bytes) // 10000)
    sampled = list(audio_bytes[::step])

    # Compute RMS in windows
    window = max(1, len(sampled) // 300)
    envelope = []
    for i in range(0, len(sampled) - window, window):
        chunk = sampled[i:i + window]
        rms = math.sqrt(sum(float(b) * float(b) for b in chunk) / len(chunk))
        envelope.append(rms)

    return envelope


def describe_mp3(path):
    """Full MP3 analysis."""
    info = parse_mp3(path)
    envelope = compute_envelope(path)
    if envelope:
        info["envelope_peaks"] = len([v for v in envelope if v > np.mean(envelope) * 1.5])
        info["envelope_mean"] = round(float(np.mean(envelope)), 1)
        info["envelope_max"] = round(float(np.max(envelope)), 1)
    return info


def plot_mp3(path, info):
    """Generate waveform + envelope plot."""
    envelope = compute_envelope(path)
    time_axis = np.linspace(0, info["duration_sec"], len(envelope))

    fig, ax = plt.subplots(1, 1, figsize=(14, 4))
    fig.suptitle(f"MP3: {path.name}", fontsize=13, fontweight="bold")

    ax.plot(time_axis, envelope, color="#e74c3c", linewidth=1.0)
    ax.fill_between(time_axis, envelope, alpha=0.15, color="#e74c3c")
    ax.set_xlabel("Time (seconds)")
    ax.set_ylabel("Amplitude (approx)")
    ax.set_title(f"Amplitude Envelope  |  {info['duration_sec']}s  |  {info['bitrate_kbps']}kbps  |  {info['mpeg_version']}  |  {info['frame_count']} frames")
    ax.set_xlim(0, info["duration_sec"])
    ax.grid(True, alpha=0.3)

    # Mark detected peaks
    mean_val = np.mean(envelope)
    for i in range(1, len(envelope) - 1):
        if envelope[i] > mean_val * 1.5 and envelope[i] > envelope[i - 1] and envelope[i] > envelope[i + 1]:
            ax.axvline(x=time_axis[i], color="#2ecc71", alpha=0.3, linewidth=0.5)

    plt.tight_layout()
    out_path = OUT_DIR / f"{path.stem}_waveform.png"
    plt.savefig(out_path, dpi=120, bbox_inches="tight")
    plt.close()
    return out_path


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    mp3_files = sorted(MP3_DIR.glob("*.mp3"))

    if not mp3_files:
        print("No MP3 files found!")
        return

    all_info = []
    for mp3_path in mp3_files:
        print(f"\n{'=' * 60}")
        print(f"File: {mp3_path.name}")
        print(f"{'=' * 60}")

        info = describe_mp3(mp3_path)
        for k, v in info.items():
            print(f"  {k}: {v}")
        all_info.append((mp3_path, info))

        img_path = plot_mp3(mp3_path, info)
        print(f"  chart: {img_path}")

    # Comparison summary
    if len(all_info) > 1:
        print(f"\n{'=' * 60}")
        print("对比总结")
        print(f"{'=' * 60}")
        print(f"  {'文件':<30} {'时长':>8} {'比特率':>8} {'帧数':>8} {'峰值数':>8}")
        print(f"  {'-' * 62}")
        for mp3_path, info in all_info:
            peaks = info.get("envelope_peaks", "?")
            print(f"  {mp3_path.name:<30} {info['duration_sec']:>7.2f}s {info['bitrate_kbps']:>7}kbps {info['frame_count']:>8} {peaks:>8}")

    print(f"\nCharts saved to: {OUT_DIR}")


if __name__ == "__main__":
    main()
