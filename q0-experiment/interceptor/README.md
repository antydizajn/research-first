# Interceptor prototype

Fail-closed demonstrator for the gate defined in section 13 of the
manuscript, measured in sections 14, 15 and 17. Code and results EN and PL
sit in this folder: interceptor_prototype.py,
interceptor-prototype-results.md, interceptor-prototype-results-pl.md,
interceptor-heldout-results.md, interceptor-heldout-results-pl.md and
interceptor_heldout_run.py, the reproduction script added after the
held-out run.
The 60 labelled tasks in the prototype results are self-authored and
were visible while the rules were written. The 60 held-out tasks,
30 English and 30 Polish in template pairs of the same category
rather than translations, are recorded as written and hashed before
classification, with the task JSON and an external time anchor
unpublished, by a generator that had seen the design contract but
not the classifier pattern lists or the built-in task sets. The
record does not say whether the generator was the classifier author
or someone else, so held-out means recorded blindness only, not
established independence. On that held-out set, with no receipt and
no override, bypasses were 0 of 30 gold requires tasks and false
blocks 19 of 30 gold internal tasks, and no true bypass-rate bound
is claimed from 0 of 30 paired tasks. A fabricated receipt with
every field made to pass the form test and its fragment equal to the
task text itself released 18 of 30 gold requires tasks, so the
receipt test is a form test only; the original locator and timestamp
values were not recorded, and the reproduction script fixes them
explicitly. One author wrote the held-out tasks and their gold
labels, the languages are paired rather than independent, and no
second labeller measured label disagreement. These rates describe
this prototype on these task sets. They estimate no bypass rate,
false block rate or classifier accuracy on real tasks, and they
license no control claim. Human labels and users remain 0, and the
numeric limits stay unfrozen.

Iteration 2 sits in iter2/: interceptor_v2.py, run_eval.py, the
make scripts, training_burned_heldout.json, validation_iter2.json,
results_training.json, results_validation.json, FREEZE.md and the
results files EN and PL, with paths in those two files adjusted to
this folder and code and data byte-identical to the tranche
originals. Section 17 reports it: v2 was revised on the burned
held-out set, relabelled training, frozen and hashed before a new
60-task validation set was authored by the same agent, so separation
is procedural only and no separate-author validation exists yet. The freeze order rests on our own record and hashes, with no external time anchor published before the validation set was authored. On
that set, no receipt and no override, bypasses were 0 of 30 gold
requires tasks and false blocks 5 of 30 gold internal tasks, against
21 of 30 false blocks for v1 on the same tasks; recognition was 1 of
15 in English against 12 of 15 in Polish, author-side asymmetry, not
a language finding; a fabricated form-perfect receipt released 13
of 30; and no true bypass-rate bound is claimed from 0 of 30. Gold labels are one labeller's, with disagreement unmeasured: moving 1 blocked internal task to requires would read false blocks 4 of 29 and bypasses 0 of 31, and moving 1 passed internal task to requires would read 5 of 29 and bypasses 1 of 31. That
validation set is burned after the report. Run it with
python3 iter2/run_eval.py validation_iter2.json
results_validation.json from this folder, or python3 -m unittest
interceptor_v2 in iter2/.

Run locally and offline with python3 interceptor_prototype.py,
python3 interceptor_heldout_run.py for the held-out counts, or
python3 -m unittest interceptor_prototype for the tests. The hash
chain is in memory, not stored outside the agent write access, and the
receipt form test cannot tell a retrieved fragment from a fabricated
one. Both limits are measured in the results files.

MANIFEST.sha256 at the repository root covers the 58 package files,
not this folder. Package files and q0-experiment/ sit side by side at
the repository root, so the package verification script in the main
README must run on a package-only tree, not on the whole repository
root; SHA256SUMS here covers this folder.
