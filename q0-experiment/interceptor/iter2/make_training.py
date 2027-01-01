"""Extract the burned tranche-7 held-out table into training JSON.
That set is TRAINING from iteration 2 on; never report it as held-out."""
import json, pathlib, re, hashlib
base = pathlib.Path(__file__).parent
src = base.parent / "interceptor-heldout-results.md"
rows = []
for line in src.read_text().splitlines():
    m = re.match(r"\| ((?:EN|PL)-[RI]\d+) \| (requires|internal) \| \w+ \| \w+ \| (.+) \|$", line)
    if m:
        rows.append({"id": m.group(1), "gold": m.group(2), "task": m.group(3),
                     "set": "training_burned_heldout_tranche7"})
assert len(rows) == 60, len(rows)
out = {"provenance": "Tranche-7 held-out set, burned by publication of its results; "
                     "relabelled TRAINING for iteration 2. Not a held-out set anymore.",
       "source_file": "interceptor-heldout-results.md", "n": 60, "tasks": rows}
text = json.dumps(out, ensure_ascii=False, indent=2)
(base / "training_burned_heldout.json").write_text(text)
print(len(rows), hashlib.sha256(text.encode()).hexdigest())
