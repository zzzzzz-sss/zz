# 🎤 Hey Zaki — Wake Word Detection

A production-ready, edge-optimized streaming keyword spotting system built with MixConv and TFLite.

---

## 📁 Repository Structure

```
hey-zaki-wake-word/
├── quickstart.py                  ★ START HERE
├── requirements.txt
│
├── src/                           # Core library
│   ├── audio_frontend.py          # Mel-spectrogram + PCAN + AGC
│   ├── model.py                   # MixConv streaming architecture
│   ├── inference.py               # TFLite inference engine (int8)
│   ├── decision_smoother.py       # Multi-window aggregation + cooldown
│   ├── streaming_detector.py      # End-to-end pipeline
│   └── utils.py                   # Config, audio helpers
│
├── training/
│   ├── train_model.py             # Full training script
│   ├── dataset_generator.py       # Audio loading + feature extraction
│   ├── augmentation.py            # SpecAugment, pitch, time-stretch
│   ├── create_synthetic_dataset.py# Synthetic data generator
│   ├── positive/                  # Put real "Hey Zaki" .wav files here
│   └── negative/                  # Put background noise .wav files here
│
├── examples/
│   ├── realtime_detection.py      # Live microphone detection
│   └── benchmark.py               # Performance benchmarking
│
├── tests/
│   ├── test_audio_frontend.py
│   ├── test_model.py
│   └── test_integration.py
│
├── config/
│   └── config.yaml                # All tunable parameters
│
├── models/                        # Generated after training
│   ├── hey_zaki_model.tflite
│   └── hey_zaki_model.h5
│
└── data/training/
    ├── positive/                  # Synthetic/real positive samples
    └── negative/                  # Synthetic/real negative samples
```

---

## 🚀 Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the quickstart (generates synthetic data + trains + exports)
```bash
python quickstart.py
```

### 3. Real-time detection
```bash
python examples/realtime_detection.py --model models/hey_zaki_model.tflite
```

### 4. Benchmark performance
```bash
python examples/benchmark.py --benchmark all
```

### 5. Run tests
```bash
pytest tests/ -v
```

---

## 🎯 Training on Real Data

### Step 1 — Record "Hey Zaki" samples
Record 100–500 WAV files (16 kHz, mono, ~1 second each) of yourself or others saying "Hey Zaki".

Place them in `training/positive/`.

### Step 2 — Collect negative samples
Download background noise / speech datasets (e.g. Mozilla Common Voice, FreeSound).
Place WAV files in `training/negative/`.

Recommended ratio: **1 positive : 3–5 negatives**.

### Step 3 — Train
```bash
python training/train_model.py \
  --data-dir training \
  --epochs 50 \
  --batch-size 32
```

The trained `.tflite` model appears in `models/`.

---

## ⚡ Performance Targets

| Metric              | Target       |
|---------------------|--------------|
| Model size          | 50–100 KB    |
| Inference latency   | 25–35 ms     |
| RAM usage           | 10–15 KB     |
| False accept rate   | < 1/hour     |
| True accept rate    | > 95%        |

---

## 🔧 Configuration (`config/config.yaml`)

```yaml
audio:
  sample_rate: 16000
  window_size_ms: 30
  stride_ms: 10
  num_mfcc_features: 40

model:
  architecture: "mixconv_streaming"
  quantization_type: "int8"

detection:
  probability_threshold: 0.80
  min_detections_in_window: 2
  cooldown_ms: 1000

training:
  optimizer: "adam"
  learning_rate: 0.001
  batch_size: 32
  epochs: 50
```

---

## 🏗 Architecture

```
Audio Input (16 kHz, mono)
       ↓
AudioFrontend
  • 30ms Hann window, 10ms stride
  • 40 mel-scale features
  • PCAN normalization
  • Noise suppression + AGC
       ↓
MixConv Streaming Model
  • Stem conv → 4 MixConv blocks
  • Mixed kernels: 3×3, 5×5, 7×7
  • Int8 quantized (~80 KB)
       ↓
TFLiteInferenceEngine
  • Int8 → float32 dequantization
  • Latency tracking
       ↓
DecisionSmoother
  • EMA smoothing (α=0.4)
  • Multi-frame window vote
  • Cooldown gate (1 second)
       ↓
Detection Event + Callbacks
```

---

## 🚢 Deployment Targets

| Platform     | Notes                              |
|--------------|------------------------------------|
| Raspberry Pi | ARM Cortex-A72; use TFLite runtime |
| ESP32        | Use TFLite Micro port              |
| Jetson Nano  | GPU-accelerated via TFLite         |
| Android/iOS  | Native TFLite support              |
| STM32H7      | TFLite Micro (no OS required)      |

---

## 📜 License

MIT License. See `LICENSE` for details.
"# zz" 
