import json
from collections import Counter

REQUIRED_KEYS = {"text", "intent", "contact", "app", "message", "language", "needs_confirmation"}
seen_texts = set()
errors = []
langs = Counter()
intents = Counter()
total = 0

with open("dataset.jsonl", "r", encoding="utf-8") as f:
    for line_no, raw in enumerate(f, start=1):
        line = raw.strip()
        if not line:
            errors.append(f"Line {line_no}: empty line")
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError as e:
            errors.append(f"Line {line_no}: invalid JSON -> {e}")
            continue

        missing = REQUIRED_KEYS - set(obj.keys())
        if missing:
            errors.append(f"Line {line_no}: missing keys {sorted(missing)}")
            continue

        total += 1
        text = obj["text"].strip().lower()
        if text in seen_texts:
            errors.append(f"Line {line_no}: duplicate text -> {obj['text']}")
        seen_texts.add(text)

        langs[obj["language"]] += 1
        intents[obj["intent"]] += 1

print(f"Valid rows: {total}")
print(f"Languages: {dict(langs)}")
print(f"Intents: {dict(intents)}")
print(f"Issues found: {len(errors)}")
for err in errors[:20]:
    print(" -", err)
