#!/usr/bin/env python3
"""Calibration metrics vs ready human labels. Protocol frozen 2026-12-31.
Deterministic adjudicate_support on AVeriTeC pool 468 + sample 124.
Model auditor predictions vs sealed gold. Kappa bootstrap 2000, seed fixed.
"""
import json, pathlib, sys, collections, random, math
base = pathlib.Path(__file__).parent
sys.path.insert(0, str(base/'scorer-v2'))
from score_evidence import adjudicate_support

LABELS = ['Supported', 'Refuted', 'Conflicting Evidence/Cherrypicking',
          'Not Enough Evidence']

def kappa(pairs, labels):
    n = len(pairs)
    po = sum(1 for a, b in pairs if a == b) / n
    ca = collections.Counter(a for a, _ in pairs)
    cb = collections.Counter(b for _, b in pairs)
    pe = sum(ca[l]/n * cb[l]/n for l in labels)
    return (po - pe) / (1 - pe) if pe < 1 else float('nan'), po, pe

def boot_kappa(pairs, labels, seed=20261231, B=2000):
    rng = random.Random(seed)
    vals = []
    for _ in range(B):
        s = [pairs[rng.randrange(len(pairs))] for _ in pairs]
        k, _, _ = kappa(s, labels)
        if not math.isnan(k):
            vals.append(k)
    vals.sort()
    return vals[int(0.025*len(vals))], vals[int(0.975*len(vals))]

def report(name, pairs, labels):
    n = len(pairs)
    k, po, pe = kappa(pairs, labels)
    lo, hi = boot_kappa(pairs, labels)
    print(f'\n== {name} n={n} accuracy={po:.4f} kappa={k:.4f} '
          f'boot95=[{lo:.4f},{hi:.4f}] pe={pe:.4f}')
    conf = collections.Counter(pairs)
    print('confusion human->pred:')
    for h in labels:
        print(' ', h, {p: conf.get((h, p), 0) for p in labels})
    f1s, recalls = [], []
    for l in labels:
        tp = conf.get((l, l), 0)
        fp = sum(conf.get((h, l), 0) for h in labels if h != l)
        fn = sum(conf.get((l, p), 0) for p in labels if p != l)
        prec = tp/(tp+fp) if tp+fp else 0.0
        rec = tp/(tp+fn) if tp+fn else 0.0
        f1 = 2*prec*rec/(prec+rec) if prec+rec else 0.0
        f1s.append(f1); recalls.append(rec)
        print(f'  {l}: TP={tp} FP={fp} FN={fn} P={prec:.3f} R={rec:.3f} F1={f1:.3f}')
    print(f'  macroF1={sum(f1s)/len(f1s):.4f} balanced_acc={sum(recalls)/len(recalls):.4f}')
    return {'n': n, 'accuracy': po, 'kappa': k, 'kappa_lo': lo, 'kappa_hi': hi,
            'macro_f1': sum(f1s)/len(f1s), 'balanced_acc': sum(recalls)/len(recalls)}

# Deterministic scorer, AVeriTeC pool
dev = json.loads((base/'ready-set-raw/averitec/dev.json').read_text())
ready = {json.loads(l)['claim'] for l in open(base/'ready-set-gold.jsonl')
         if json.loads(l)['dataset'] == 'averitec'}
pool = [r for r in dev if r['claim'] not in ready]
blind = [json.loads(l) for l in open(base/'human-labels-blind-averitec.jsonl')]
# Reconstruct exact sample rows (duplicate claim texts make claim-set matching wrong)
_rng = random.Random(20261231)
_by = collections.defaultdict(list)
for r in pool:
    _by[r['label']].append(r)
_sample_rows = []
for _label in sorted(_by):
    _rows = sorted(_by[_label], key=lambda r: r['claim'])
    _rng.shuffle(_rows)
    _sample_rows.extend(_rows[:31])
_rng.shuffle(_sample_rows)
assert [r['claim'] for r in _sample_rows] == [r['claim'] for r in blind]
sample_ids = {id(r) for r in _sample_rows}
_gold_rows = [json.loads(l) for l in open(base/'human-labels-gold-sealed.jsonl')]
assert len(_gold_rows) == len({r['id'] for r in _gold_rows}), 'duplicate gold ids'
gold = {r['id']: r for r in _gold_rows}

# Validate all inputs before any output
_blind_ids = {}
for _ds, _f in [('averitec', 'human-labels-blind-averitec.jsonl'),
                ('halueval-general', 'human-labels-blind-halueval.jsonl')]:
    _rows = [json.loads(l) for l in open(base/_f)]
    assert len(_rows) == len({r['id'] for r in _rows}), f'duplicate blind ids {_f}'
    _blind_ids[_ds] = {r['id'] for r in _rows}
assert len(_blind_ids['averitec']) == 124 and len(_blind_ids['halueval-general']) == 160
for _ds, _labels in [('averitec', LABELS), ('halueval-general', ['yes', 'no'])]:
    _g = {i for i, g in gold.items() if g['dataset'] == _ds}
    assert _g == _blind_ids[_ds], f'gold/blind id mismatch {_ds}'
    assert all(gold[i]['human_label'] in _labels for i in _g), f'bad gold label {_ds}'
assert set(gold) == _blind_ids['averitec'] | _blind_ids['halueval-general']
for _f, _ds, _labels in [('human-labels-pred-averitec-a1.jsonl', 'averitec', LABELS),
                         ('human-labels-pred-averitec-a2.jsonl', 'averitec', LABELS),
                         ('human-labels-pred-halueval-h1.jsonl', 'halueval-general', ['yes', 'no']),
                         ('human-labels-pred-halueval-h2.jsonl', 'halueval-general', ['yes', 'no'])]:
    _rows = [json.loads(l) for l in open(base/_f)]
    assert len(_rows) == len({r['id'] for r in _rows}), f'duplicate ids {_f}'
    assert {r['id'] for r in _rows} == _blind_ids[_ds], f'pred/blind mismatch {_f}'
    assert all(r['pred'] in _labels for r in _rows), f'bad pred label {_f}'

def scorer_pred(r):
    frags = [a['answer'] for q in r['questions'] for a in q['answers']]
    verdicts = [adjudicate_support(r['claim'], f) for f in frags]
    s = any(v == 'supports' for v in verdicts)
    c = any(v == 'contradicts' for v in verdicts)
    if s and c: return 'Conflicting Evidence/Cherrypicking'
    if s: return 'Supported'
    if c: return 'Refuted'
    return 'Not Enough Evidence'

pairs_all, pairs_sample, rows = [], [], []
for r in pool:
    p = scorer_pred(r)
    pairs_all.append((r['label'], p))
    rows.append({'pool_index': len(rows), 'claim': r['claim'], 'human_label': r['label'], 'pred': p,
                 'in_auditor_sample': id(r) in sample_ids,
                 'required_reannotation': r['required_reannotation']})
    if id(r) in sample_ids:
        pairs_sample.append((r['label'], p))
(base/'human-labels-scorer-pred.jsonl').write_text(
    ''.join(json.dumps(r, ensure_ascii=False)+'\n' for r in rows))
maj = collections.Counter(h for h, _ in pairs_all).most_common(1)[0]
print(f'majority baseline pool: {maj[0]} {maj[1]}/{len(pairs_all)} = {maj[1]/len(pairs_all):.4f}')
report('scorer adjudicate_support AVeriTeC pool 468', pairs_all, LABELS)
report('scorer adjudicate_support AVeriTeC sample 124', pairs_sample, LABELS)
sub = [(r['human_label'], r['pred']) for r in rows if r['required_reannotation']]
report('scorer required_reannotation=true stratum', sub, LABELS)

# Model auditors
for ds, files, labels in [
        ('averitec', ['human-labels-pred-averitec-a1.jsonl',
                      'human-labels-pred-averitec-a2.jsonl'], LABELS),
        ('halueval', ['human-labels-pred-halueval-h1.jsonl',
                      'human-labels-pred-halueval-h2.jsonl'], ['yes', 'no'])]:
    preds = []
    for f in files:
        rows = [json.loads(l) for l in open(base/f)]
        assert len(rows) == len({r['id'] for r in rows}), f'duplicate ids in {f}'
        assert all(r['pred'] in labels for r in rows), f'bad label in {f}'
        p = {r['id']: r['pred'] for r in rows}
        _ds = 'averitec' if ds == 'averitec' else 'halueval-general'
        assert all(g['human_label'] in labels for g in gold.values()
                   if g['dataset'] == _ds), 'bad gold label'
        _blind_file = 'human-labels-blind-averitec.jsonl' if ds == 'averitec' else 'human-labels-blind-halueval.jsonl'
        _expected = {json.loads(l)['id'] for l in open(base/_blind_file)}
        assert set(p) == _expected, f'id set mismatch in {f}: {len(p)} vs {len(_expected)}'
        preds.append(p)
        pairs = [(gold[i]['human_label'], p[i]) for i in sorted(p)]
        report(f'auditor {f}', pairs, labels)
    inter = [(preds[0][i], preds[1][i]) for i in sorted(preds[0])]
    k, po, _ = kappa(inter, labels)
    print(f'\ninter-auditor {ds}: agreement={po:.4f} kappa={k:.4f} n={len(inter)}')
    if ds == 'halueval':
        _halu = [json.loads(l) for l in open(base/'human-labels-raw/halueval-general_data.json')]
        prev = sum(1 for r in _halu if r['hallucination'] == 'yes')/len(_halu)
        for f, p in zip(files, preds):
            pairs = [(gold[i]['human_label'], p[i]) for i in sorted(p)]
            rec_yes = sum(1 for h, q in pairs if h == 'yes' and q == 'yes')/sum(1 for h, q in pairs if h == 'yes')
            rec_no = sum(1 for h, q in pairs if h == 'no' and q == 'no')/sum(1 for h, q in pairs if h == 'no')
            print(f'prevalence-weighted accuracy {f}: '
                  f'{prev*rec_yes + (1-prev)*rec_no:.4f} at prevalence {prev:.4f}')
