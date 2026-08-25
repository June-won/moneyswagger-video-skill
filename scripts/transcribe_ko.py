import json, sys
from faster_whisper import WhisperModel

audio = sys.argv[1]
out = sys.argv[2]
model = WhisperModel("small", device="cpu", compute_type="int8")
segments, info = model.transcribe(audio, language="ko", word_timestamps=True, vad_filter=True)
words = []
i = 0
for seg in segments:
    for w in seg.words or []:
        words.append({"id": f"w{i}", "text": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3)})
        i += 1
with open(out, "w", encoding="utf-8") as f:
    json.dump(words, f, ensure_ascii=False, indent=1)
print(f"wrote {len(words)} words, last end = {words[-1]['end'] if words else 'n/a'}")
