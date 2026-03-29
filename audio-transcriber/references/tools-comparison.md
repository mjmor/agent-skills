# Transcription Tools Comparison

Comparison of the two transcription engines supported by the audio-transcriber skill.

## Overview

| Tool | Type | Speed | Quality | Cost | Privacy | Offline | Languages |
|------|------|-------|---------|------|---------|---------|-----------|
| **Faster-Whisper** | Open-source | ⚡⚡⚡⚡⚡ | ⭐⭐⭐⭐⭐ | Free | 100% | ✅ | 99 |
| **Whisper** | Open-source | ⚡⚡⚡ | ⭐⭐⭐⭐⭐ | Free | 100% | ✅ | 99 |

---

## Faster-Whisper (Recommended)

### Pros
✅ **4-5x faster** than original Whisper
✅ **Same quality** as original Whisper
✅ **Lower memory usage** (50-60% less RAM)
✅ **Free and open-source**
✅ **100% offline** (privacy guaranteed)
✅ **Easy installation** (`pip install faster-whisper`)
✅ **Drop-in replacement** for Whisper

### Cons
❌ Requires Python 3.8+
❌ Initial model download (~100MB-1.5GB)
❌ GPU optional but speeds up significantly

### Installation

```bash
pip install faster-whisper
```

### Usage Example

```python
from faster_whisper import WhisperModel

# Load model (auto-downloads on first run)
model = WhisperModel("base", device="cpu", compute_type="int8")

# Transcribe
segments, info = model.transcribe("audio.mp3")

# Print results
for segment in segments:
    print(f"[{segment.start:.2f}s -> {segment.end:.2f}s] {segment.text}")
```

### Model Sizes

| Model | Size | RAM | Speed (CPU) | Quality |
|-------|------|-----|-------------|---------|
| `tiny` | 39 MB | ~1 GB | Very fast (~10x realtime) | Basic |
| `base` | 74 MB | ~1 GB | Fast (~7x realtime) | Good |
| `small` | 244 MB | ~2 GB | Moderate (~4x realtime) | Very good |
| `medium` | 769 MB | ~5 GB | Slow (~2x realtime) | Excellent |
| `large` | 1550 MB | ~10 GB | Very slow (~1x realtime) | Best |

**Recommendation:** `small` or `medium` for production use.

---

## Whisper (Fallback)

### Pros
✅ **Official OpenAI model**
✅ **Excellent quality**
✅ **Free and open-source**
✅ **100% offline**
✅ **Well-documented**
✅ **Large community**

### Cons
❌ **Slower** than Faster-Whisper (4-5x)
❌ **Higher memory usage**
❌ Requires PyTorch (large dependency)
❌ GPU highly recommended for larger models

### Installation

```bash
pip install openai-whisper
```

### Usage Example

```python
import whisper

# Load model
model = whisper.load_model("base")

# Transcribe
result = model.transcribe("audio.mp3")

# Print results
print(result["text"])
```

### When to Use Whisper vs. Faster-Whisper

**Use Faster-Whisper if:**
- Speed is important
- Limited RAM available
- Processing many files

**Use Original Whisper if:**
- Faster-Whisper installation issues
- Need exact OpenAI implementation
- Already have Whisper in project dependencies

---

## Performance Benchmarks

**Test:** 1-hour podcast (MP3, 44.1kHz, stereo)

| Tool | Processing Time | Accuracy | Cost |
|------|----------------|----------|------|
| Faster-Whisper (small) | 8 min | 94% | $0 |
| Whisper (small) | 32 min | 94% | $0 |

*Benchmarks run on MacBook Pro M1, 16GB RAM*

---

## Conclusion

**For the audio-transcriber skill:**

1. **Primary:** Faster-Whisper (best balance of speed, quality, privacy, and cost)
2. **Fallback:** Whisper (if Faster-Whisper is unavailable)
