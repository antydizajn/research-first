# fix48 human labels freeze receipt

Frozen 2027-01-01 03:36 CET, before the auditor read the blind file and
before the scorer was run. Protocol: fix48-human-protocol.md.

- fix48-human-protocol.md sha256
  15590fa41b3bdc429025c51cdbb6fe5b63a8ddddb6f11c1553fcc40aa66f1f4d
- fix48-human-sources-licenses.md sha256
  f1e55f74666966a65161cc614209f67e845bb04d7a9ec1a632217
- fix48-human-make-sample.py sha256
  68fff83dbc3ec07a21cb9937d960d5d614235d8f9ed56965b0409c3ec000b89a
- fix48-human-score.py sha256
  ecb419aca3aca5d930856e53d8fe9a8dadfb6ed1056cb28e4c28bc596605d7ea
- blind file, 90 rows, kept outside the article folder because it
  contains S2ORC abstract text that is not redistributed here, sha256
  1dd95b6d57b4d7ce6ca2a1ca04c1177ba440094273f8c26f2981edfa64328f30
- fix48-human-gold-scifact.jsonl, 90 rows, sealed until auditor
  predictions are frozen, sha256
  1d27c53ee23739346bdae3d5cfcab68d05474768f29bb4eff54f21ccbcde308e
- sample: seed 20270101, 30 SUPPORT, 30 CONTRADICT, 30 NEI of 90,
  from SciFact dev pool 300 (SUPPORT 124, CONTRADICT 64, NEI 112)
- scorer-v2/score_evidence.py sha256
  d37755e6ea8112cc745e5d66532a1388701ac7452466aa6ffb1849838a33ee08

Known before freeze: schemas, pool and sample class counts, licence
split. Not seen before freeze: any claim-to-label pairing in the sample,
any auditor or scorer prediction, any metric.
