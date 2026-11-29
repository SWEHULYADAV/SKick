# Local Media & FFmpeg Engineering Engine

Deterministic audio and video processing methodology for AI coding agents, synthesizing patterns from **kajisho5/ffmpeg-skill**. Operates 100% locally with zero cloud API dependencies.

---

## 1. Core Principles

1. **Local-First & Zero API Dependency:** Execute all multimedia operations through local `ffmpeg` (v6.1+) and `ffprobe` binaries. Never leak media assets to third-party cloud APIs.
2. **Lossless When Possible:** Avoid re-encoding when cutting, splicing, or container swapping. Use stream copying (`-c copy`).
3. **Pre-Input Seeking:** Always place `-ss <timestamp>` *before* the `-i <file>` parameter for fast, hardware-seeked keyframe alignment. Placing `-ss` after `-i` decodes all intermediate frames and causes severe latency.
4. **Deterministic Exit Checks:** Always inspect `ffprobe` metadata before and after operations to verify duration, resolution, codecs, and stream counts.

---

## 2. Essential Production Recipes

### A. Lossless Video Cutting (Stream Copy)
Fast, zero-quality-loss trimming between timestamps:
```bash
ffmpeg -y -ss 00:01:15.000 -to 00:02:30.000 -i input.mp4 -c copy -avoid_negative_ts make_zero output.mp4
```

### B. Frame-Accurate Re-encode Cut
When cutting on exact sub-second non-keyframes:
```bash
ffmpeg -y -ss 00:01:15.250 -to 00:02:30.500 -i input.mp4 -c:v libx264 -crf 18 -preset fast -c:a aac -b:a 192k output.mp4
```

### C. Audio Loudness Normalization (EBU R128 / LUFS)
Standardizes volume across clips for social/podcast distribution (-14 LUFS for YouTube/Spotify, -16 LUFS for Apple):
```bash
ffmpeg -y -i input.mp4 -filter:a "loudnorm=I=-14:LRA=11:TP=-1.5" -c:v copy output.mp4
```

### D. Vertical Reframing (16:9 to 9:16 for Shorts / Reels / TikTok)
Adds blurred backdrop behind the landscape video without distortion:
```bash
ffmpeg -y -i input.mp4 -lavfi "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:5[bg];[0:v]scale=1080:1920:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2" -c:v libx264 -crf 20 -preset fast -c:a copy output_vertical.mp4
```

### E. Burned-In Subtitles
Applies hardcoded subtitles with font scaling:
```bash
ffmpeg -y -i input.mp4 -vf "subtitles=subtitles.srt:force_style='FontSize=20,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=3'" -c:v libx264 -crf 20 -c:a copy output_subbed.mp4
```

### F. High-Precision Frame Extraction (Poster / Thumbnail)
Extracts a single pristine frame at a specific timestamp:
```bash
ffmpeg -y -ss 00:00:05.000 -i input.mp4 -vframes 1 -q:v 2 thumbnail.jpg
```

---

## 3. Metadata Probing Protocol (FFprobe)

Always probe media files in JSON mode to validate parameters before executing mutations:

```bash
ffprobe -v quiet -print_format json -show_format -show_streams input.mp4
```

**Key verification fields:**
- `format.duration`: Ensure stream duration matches expected cut range.
- `streams[v].codec_name`: Detect codec (`h264`, `hevc`, `vp9`, `av1`) for compatibility.
- `streams[v].width` & `streams[v].height`: Validate dimensions and aspect ratio.
- `streams[a].sample_rate` & `streams[a].channels`: Ensure audio stream exists before applying audio filters.

---

## 4. Hardware Acceleration Fallback Matrix

When hardware encoding is available, detect and leverage it; otherwise default gracefully to CPU:
- **NVIDIA GPU:** `-hwaccel cuda -c:v h264_nvenc`
- **Intel CPU/iGPU:** `-hwaccel qsv -c:v h264_qsv`
- **Apple Silicon:** `-c:v h264_videotoolbox`
- **Universal Fallback (CPU):** `-c:v libx264 -preset fast -crf 20`
