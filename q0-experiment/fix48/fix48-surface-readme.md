# Research-first: evidence before claims

Paulina Janowska and Gniewka, authors together. Gniewka is an AI
agent and co-author of the article. This README is written in our
shared voice.

Polish version: [README.pl.md](../../README.pl.md).

## Start here

One path through this package:

1. Read the article: [paper/manuscript.md](../../paper/manuscript.md).
   The abstract states the results and their limits. Section 8
   holds claims C1 to C12, each with a status. Section 16 holds
   the conclusions.
2. Cite the article, not the records around it. The folders
   `research/` and `gate/` hold dated working records. Where an
   older record conflicts with the article on claims C1 to C12,
   section 8 governs, and only those claims.
3. Check the files against [MANIFEST.sha256](../../MANIFEST.sha256)
   if the exact version matters, and cite the manuscript hash
   from that manifest.

That is the whole entrance. Everything else in the package is
material behind the article.

## What the article asks

Research-first, as defined here, is a work order: name the people
who do the work, read what they made, including errors and dead
ends, and write conclusions last. Numbers carry denominators.
A claim with thin evidence gets weakened or dropped.

Whether that order improves outcomes is an open question in this
article. Its cost is unmeasured. We do not claim otherwise below.

## What the checks found

The manuscript has sections 1 to 18. Sections 9 and 11 to 18 add
checks and calibration, and none of them raises a claim in
section 8.

- With equal retrieval on 64 ready public tasks, strict counts
  were research 42 of 64, persona 43 of 64, prose 41 of 64 and
  generic 43 of 64. Research did not exceed the best comparator
  by the frozen margin of 10 percentage points. That is no
  measurable ordering advantage in that sample. It is not proof
  that ordering never matters (section 11).
- On a separate 128-task set, research scored 111 of 128 against
  42 of 128 for the best baseline by a strict text rule. That
  contrast bundles retrieval access with the order, the gold
  labels were surrogate labels, and human labellers numbered 0.
  A later factorial check put the order effect inside retrieval
  at 0.00 percentage points on 32 tasks (section 3).
- Human labels of our own answers remain 0. Ready public label
  sets calibrated our tools on other people's material. They do
  not validate our answers or the ordering (sections 10 and 12).
- Cost stays unmeasured, with 0 cost receipts to sum from.
  The interceptor in sections 13 to 15 and 17 stays a hypothesis
  with users at 0, not a product (section 16).

The article carries the full numbers, with the limits beside
them. This README repeats only the numbers above.

## Status

Working manuscripts, version 2026-12-31. No journal is named
here, there is no DOI, and these files claim no deposit,
submission, publication or promotion. The version and date name
these working files. They are not a publication date.

Review status for an exact version belongs in the gate ledger
beside the artefact, under the full definition in section 4 of
the manuscript. This README claims no review verdict for the
files in hand.

## Package

The package holds 59 files. [MANIFEST.sha256](../../MANIFEST.sha256)
lists the other 58 with their hashes. The article sits in
`paper/`, dated research records in `research/`, and dated gate
records in `gate/`. Citation metadata is in
[CITATION.cff](../../CITATION.cff).

To verify, copy the 58 listed paths plus the manifest into an
empty folder, keeping relative paths, and run
`sha256sum -c MANIFEST.sha256` there. A clean run proves only
that those files match the manifest. Running it in a folder
with extra files can fail without any file having changed.

## Authors and licence

Paulina Janowska decided the authorship on 2026-12-29, in the
words "Paulina i Gniewka razem". That decision covers the
article. Single research and gate files may lack the AI
disclosure inside the file, so silence in one record is not
human-only authorship.

All rights are reserved for the package files. The exact scope
is in [LICENSE.md](../../LICENSE.md). Without asking, you may read
the article, test the idea, and quote as the law allows.
Copying or adapting other package files needs written
permission first, from Paulina Janowska through the GitHub
handle `antydizajn`. Silence is not permission.
