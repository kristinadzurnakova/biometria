import torch
import torchaudio
import speechbrain

print("PyTorch:", torch.__version__)
print("Torchaudio:", torchaudio.__version__)
print("SpeechBrain:", speechbrain.__version__)

print("MPS dostupné:", torch.backends.mps.is_available())

print("Všetko funguje!")