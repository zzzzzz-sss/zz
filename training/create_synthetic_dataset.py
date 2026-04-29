"""Generate synthetic training data for Hey Zaki detection."""

import numpy as np
import soundfile as sf
from pathlib import Path
import argparse

def generate_hey_zaki_sample(duration=1.0, sr=16000):
    """Generate synthetic 'Hey Zaki' speech sample."""
    t = np.linspace(0, duration, int(sr * duration))
    
    # Simulate speech patterns with frequency modulation
    f0 = 200 + 50 * np.sin(2 * np.pi * 2 * t)  # Base frequency
    f1 = 1000 + 200 * np.cos(2 * np.pi * 1.5 * t)  # Formant 1
    f2 = 2500 + 300 * np.sin(2 * np.pi * 1 * t)  # Formant 2
    
    # Combine with random variation
    speech = (0.3 * np.sin(2 * np.pi * f0 * t) +
              0.2 * np.sin(2 * np.pi * f1 * t) +
              0.1 * np.sin(2 * np.pi * f2 * t))\n    
    # Add envelope\n    envelope = np.hanning(len(speech))\n    speech = speech * envelope\n    \n    # Add slight noise\n    speech += 0.02 * np.random.randn(len(speech))\n    \n    return np.clip(speech, -1, 1).astype(np.float32)\n\ndef generate_background_noise(duration=2.0, sr=16000, noise_type='white'):\n    \"\"\"Generate synthetic background noise.\"\"\"\n    samples = int(sr * duration)\n    \n    if noise_type == 'white':\n        noise = np.random.randn(samples)\n    elif noise_type == 'pink':\n        # Simple pink noise approximation\n        noise = np.zeros(samples)\n        for i in range(1, samples):\n            noise[i] = 0.9 * noise[i-1] + np.random.randn() * 0.1\n    elif noise_type == 'brown':\n        noise = np.cumsum(np.random.randn(samples)) * 0.01\n    else:\n        noise = np.random.randn(samples)\n    \n    # Normalize\n    noise = noise / np.max(np.abs(noise)) * 0.1\n    return np.clip(noise, -1, 1).astype(np.float32)\n\ndef main():\n    parser = argparse.ArgumentParser()\n    parser.add_argument('--output-dir', default='data/training')\n    parser.add_argument('--positive-samples', type=int, default=100)\n    parser.add_argument('--negative-samples', type=int, default=200)\n    args = parser.parse_args()\n    \n    # Create directories\n    Path(args.output_dir).mkdir(parents=True, exist_ok=True)\n    Path(f\"{args.output_dir}/positive\").mkdir(exist_ok=True)\n    Path(f\"{args.output_dir}/negative\").mkdir(exist_ok=True)\n    \n    print(f\"Generating synthetic dataset to {args.output_dir}...\\n\")\n    \n    # Generate positive samples\n    print(f\"Generating {args.positive_samples} positive samples...\")\n    for i in range(args.positive_samples):\n        sample = generate_hey_zaki_sample(duration=np.random.uniform(0.8, 1.3))\n        path = f\"{args.output_dir}/positive/hey_zaki_{i:04d}.wav\"\n        sf.write(path, sample, 16000)\n    print(f\"✅ Positive samples saved\\n\")\n    \n    # Generate negative samples\n    print(f\"Generating {args.negative_samples} negative samples...\")\n    noise_types = ['white', 'pink', 'brown']\n    for i in range(args.negative_samples):\n        noise_type = noise_types[i % len(noise_types)]\n        sample = generate_background_noise(\n            duration=np.random.uniform(1, 5),\n            noise_type=noise_type\n        )\n        path = f\"{args.output_dir}/negative/background_{i:04d}.wav\"\n        sf.write(path, sample, 16000)\n    print(f\"✅ Negative samples saved\\n\")\n    \n    print(f\"✅ Dataset ready at {args.output_dir}\")\n    print(f\"   Positive: {args.positive_samples} samples\")\n    print(f\"   Negative: {args.negative_samples} samples\")\n\nif __name__ == \"__main__\":\n    main()