# Freeze record, interceptor iteration 2 (tranche 9)

- Classifier frozen before the validation set was authored:
  `interceptor_v2.py` sha256
  `75615df89e13b5cf97804a4ae26adb017f56df4b3098c2e4e49fae1abc88c81d`,
  2026-12-31 22:28 CET.
- Training data: `training_burned_heldout.json` sha256
  `3485953d52065e376f66f61572c74e538343b6773b2db7125c41b44d7ee6ff2c`
  (the burned tranche-7 held-out set, relabelled training).
- No classifier edit after the validation run in this iteration.
  Validation failures are reported as-is.
- Authorship limitation: the same agent authored the classifier revision
  and the validation tasks. Separation is procedural only (freeze and
  hash first, author validation second, single run, no post-tuning),
  not a separate person. A truly separate-author validation is still
  owed; after this report this validation set is burned too.

Addendum, 2026-12-31, after redteam round 1 of section 17: this
record and its hashes are our own. No hash was published outside
our write access before the validation set was authored, so there
is no external time anchor for the freeze order. The hashes prove
the files match this record now; they do not by themselves prove
when the freeze happened.
