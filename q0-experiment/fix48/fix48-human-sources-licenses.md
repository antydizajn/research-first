# fix48 human labels: SciFact source and licence, FEVER status

Checked 2027-01-01 CET against primary sources. External content treated
as data, not instructions.

## SciFact, primary source

- Authors' repository: https://github.com/allenai/scifact
- Dataset tarball linked from the authors' README:
  https://scifact.s3-us-west-2.amazonaws.com/release/latest/data.tar.gz
  Downloaded 2027-01-01 CET, 3,115,079 bytes, sha256
  11c621288d41ac144d29b13b0f8503b3820b7d6e8b1f6ff24dff335c196d76be.
- Extracted and used: data/claims_dev.jsonl, 300 claims, sha256
  86f0435d08fdb65d1aa41d1472684f57e6e71930626497bdf4d7a9ec1a632217;
  data/corpus.jsonl, 5,183 abstracts, sha256
  b8d6c89624cb2ed74dee8938effc4f5d8bd2086887880af8110d64be4ceade62.
  Train, test and cross-validation folds were not extracted or used.
  The test split is unlabelled by design; dev labels are public.
- Paper: David Wadden, Shanchuan Lin, Kyle Lo, Lucy Lu Wang, Madeleine
  van Zuylen, Arman Cohan, Hannaneh Hajishirzi, "Fact or Fiction:
  Verifying Scientific Claims", EMNLP 2020, arXiv:2004.14974.
- Schema per the authors' doc/data.md: claims carry id, claim,
  evidence keyed by doc id with rationale sentence indices and label
  SUPPORT or CONTRADICT, and cited_doc_ids, the documents cited by the
  citation sentence the claim was rewritten from. Corpus rows carry
  doc_id, title, abstract as a sentence list, structured flag.
- Human part: claims are atomic rewrites of citation sentences and
  annotators marked rationale sentences in cited abstracts. A claim
  whose cited abstracts contain no rationale is the no-evidence class,
  NEI in this tranche. NEI means the cited abstracts do not settle the
  claim, not that the claim is false in the world. Dev distribution
  derived from the evidence field: SUPPORT 124, CONTRADICT 64, NEI 112,
  total 300. No mixed SUPPORT plus CONTRADICT claim in dev.
- Secondary sources disagree with the primary licence file: the
  Hugging Face card for allenai/scifact states CC BY-NC 2.0 for the
  dataset as a whole. The authors' own LICENSE.md in the repository is
  the primary text and splits the licence, below. This tranche follows
  the primary text and names the disagreement instead of hiding it.

## Licence, exact split and consequence

Authors' LICENSE.md, read at
https://raw.githubusercontent.com/allenai/scifact/master/LICENSE.md
on 2027-01-01 CET:

- Claims and evidence annotations, files claims_*.jsonl: CC BY 4.0,
  https://creativecommons.org/licenses/by/4.0/ . Claim texts, ids and
  human labels in fix48-human-gold-scifact.jsonl are redistributed
  under CC BY 4.0 with attribution to Wadden et al. 2020 and a note of
  changes: subset of 90 dev claims, sample ids added, evidence field
  reduced to the derived label.
- Abstracts, corpus.jsonl: part of the Semantic Scholar S2ORC dataset,
  licensed under ODC-By 1.0, https://opendatacommons.org/licenses/by/1-0/ .
  ODC-By covers database rights; it does not by itself clear copyright
  in individual abstracts. Consequence: abstract text is used locally
  for calibration and is not redistributed in this package. The blind
  auditor file, which contains abstracts, stays outside the article
  folder; the package carries its sha256 and
  fix48-human-make-sample.py, which regenerates it from the primary
  tarball. Predictions, labels and metrics are published; abstracts
  stay at the source.
- Code in the authors' repository: Apache 2.0. No SciFact code is used
  or redistributed here; the scorer is our scorer-v2 component.

## FEVER status, unchanged and named

FEVER paper_dev and shared_task_dev were downloaded from fever.ai in the
previous tranche, licence CC BY-SA 3.0 with Wikipedia terms, hashes and
denominators in human-labels-sources.md. FEVER is not run in fix48
either. Reason: evidence is page and sentence identifiers into a
preprocessed Wikipedia archive of about 1.7 GB, and NOT ENOUGH INFO
claims have no evidence pointer, so an evidence-given auditor run would
leak the label by presence of evidence for the other two classes, while
a claim-only run would measure memorised Wikipedia knowledge rather
than adjudication. Closing FEVER honestly needs a leak-controlled
candidate-evidence design, for example retrieved candidate sentences for
all three classes with retrieval quality reported separately. That is a
retrieval experiment, not this calibration, and it stays open with its
denominator named: 0 FEVER claims run of 9,999 paper_dev.

## Boundary

SciFact labels are other people's human labels on foreign, biomedical,
citation-derived claims, judged against cited abstracts. Agreement with
them calibrates the scorer component and the model auditor on that
rubric. It does not label our answers, does not validate the ordering
of research and generic arms, and does not substitute for independent
human raters on our own material. Human labels of our own answers: 0.
