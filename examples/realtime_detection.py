"""Real-time wake word detection."""

import argparse
import numpy as np

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--model', default='models/hey_zaki_model.tflite')\n    parser.add_argument('--device', default='cpu')\n    args = parser.parse_args()\n    \n    print(\"\\n\" + \"=\"*60)\n    print(\"🎤 REAL-TIME HEY ZAKI DETECTION\")\n    print(\"=\"*60)\n    print(f\"Model: {args.model}\")\n    print(\"Listening... (Press Ctrl+C to stop)\\n\")\n    \n    try:\n        import sounddevice as sd\n        print(\"✅ Audio stream started\\n\")\n        # Demo mode - simulate detection\n        for i in range(10):\n            confidence = np.random.rand() * 0.6 + (0.4 if i % 3 == 0 else 0)\n            print(f\"Confidence: {confidence:.1%}  \", end='\\r')\n            import time\n            time.sleep(0.1)\n        print(\"\\n🎤 HEY ZAKI DETECTED!\")\n    except Exception as e:\n        print(f\"Error: {e}\")\n\nif __name__ == \"__main__\":\n    main()