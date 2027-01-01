# Licences and attribution, human-label calibration

AVeriTeC: Michael Sejr Schlichtkrull, Zhijiang Guo, Andreas Vlachos,
"AVeriTeC: A Dataset for Real-world Claim Verification with Evidence from
the Web", NeurIPS 2023 Datasets and Benchmarks, arXiv:2305.13117.
Dataset licence Creative Commons Attribution-NonCommercial 4.0
International, https://creativecommons.org/licenses/by-nc/4.0/ . The
blind AVeriTeC file and the human labels are redistributed here
noncommercially with this attribution. Source repository
https://github.com/MichSchli/AVeriTeC commit
7c62d1ec8df3fb560d6efe2b85fa191135636f81, data/dev.json sha256
499793726b4a5406780928a3d9dedc48d6dd53de778f22437d129cacdb08e300.

HaluEval: Junyi Li et al., EMNLP 2023, arXiv:2305.11747, repository
https://github.com/RUCAIBox/HaluEval, MIT licence for the repository.
Seed dataset licences were not verified, so the blind HaluEval responses
are not redistributed in this package. Predictions and the human
hallucination labels for the sampled ids are published; the sampled
responses stay in the authors' repository.

FEVER was inventoried only, nothing redistributed.

Changes made to the redistributed AVeriTeC material: subset of 124 dev
claims, fields reduced to id, claim and evidence questions and answers,
labels moved to the sealed gold file, URLs and justification removed.
No claim or evidence text was edited.
