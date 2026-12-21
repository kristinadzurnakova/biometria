
from speechbrain.inference.speaker import SpeakerRecognition

print("Načítavam model ECAPA-TDNN...")

model = SpeakerRecognition.from_hparams(
    source="speechbrain/spkrec-ecapa-voxceleb",
    savedir="pretrained_ecapa"
)

print("Model ECAPA-TDNN bol úspešne načítaný!")
