"""Isolated, cancellable Piper synthesis worker."""
import sys
import wave
from pathlib import Path
from piper import PiperVoice, SynthesisConfig
model, output, text_file, scale = sys.argv[1:]
voice = PiperVoice.load(model)
with wave.open(output, 'wb') as wav:
    voice.synthesize_wav(Path(text_file).read_text(), wav,
                         syn_config=SynthesisConfig(length_scale=float(scale)))
