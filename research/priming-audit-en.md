> English translation. Polish original: [priming-audit.md](priming-audit.md). The Polish original is the source; in case of any discrepancy, the Polish version prevails.

# F6: real audit of priming-pilot before deposit

Date: 2026-12-29. Artifact: PAPER.md from GitHub antydizajn/priming-pilot,
fetched with the GitHub connector in this session, 24752 B, file SHA-1, 40 hexadecimal characters,
91d9be373444e8d1e3cc0317c712a3df40cf3fa4. Byte-identical
with the notes notatki-priming.md from the same day. Statistics were not recalculated
from raw data, the audit concerns the manuscript and the consistency
of package documents according to the notes.

## Gate verdict

**FAIL. Deposit held** until the blocking attacks are repaired and a renewed
attack on the corrected version. Only Paulina can lift the gate, explicitly,
for a named scope.

Correction note 2026-12-29: 51 is the count of attacks reported
in this audit, not the count of FAIL attacks. The FAIL attack
count per attack is not in the package. No frozen plan, ledger
or list of the 51 attacks with quoted evidence is in the package.
This report does not name a canon version at the verdict. This
report does not document a second gate after repair with a hash
or denominator.

Gate denominator: 3/3 redteam subagents performed, 51/51 attacks
performed (statistics 22, identification and measurement 11, deposit
and editing 18). Five mandatory classes from the skill
weight-activation-priming covered: unit of inference, selection,
judge calibration, null language, alternative explanation. Attacks
partially overlap between lenses, so 51 is the number of attacks,
not the number of independent flaws. The subagents are the same model as the auditor:
transcript independence, not model independence. Lens agreement sets
the order of checking, not the truth.

## Claim ledger (priming namespace PC1 to PC15; article claims C1 to C12 are a different ledger, PC9 judge blindness is not C9 cost)

| # | Claim | Status | Evidence and limit |
|---|---|---|---|
| PC1 | ACTIVATION beats LABEL, exp5 +1.19 CI [+0.90, +1.50], exp6 +0.92 CI [+0.58, +1.25], Holm p<0.001, adjusted value withdrawn, do not cite as a result | MEASURED, SUPPORTED_WITH_SCOPE | This generator, 24 briefs, LLM judges. The strongest claim of the package, without the adjusted value. |
| PC2 | METHOD_ONLY beats LABEL, +0.98 and +0.75, significance-after-correction claim withdrawn | MEASURED, SUPPORTED_WITH_SCOPE | As PC1, without the corrected claim. Does not separate method from specificity. |
| PC3 | A surname on top of the method does not add detectably, +0.21 and +0.17, TOST at plus minus 0.5 in exp6 | MEASURED, PARTIAL | Bounded non-detection. The 0.5 margin is more than half of the PC1 effect in exp6, no evidence the margin was set before the data. |
| PC4 | NAME_ONLY does not beat LABEL, +0.25 and +0.40 n.s., CI up to +0.69 and +0.71 | MEASURED, PARTIAL | Non-detection at N=24. Data consistent with a moderate positive effect. "Does nothing" unearned. |
| PC5 | Method does not beat GENERIC_SPECIFIC, +0.29 CI [-0.19, +0.75] | MEASURED, PARTIAL | Bounded non-detection, no equivalence at 0.5, power only for large effects, MDE about 0.67 without correction according to the redteam approximation. |
| PC6 | Generic specificity catches most or almost all of the gain | ASSUMED, CONTRADICTED in the "essentially all" form | Pointwise 0.46/0.92 beside full activation. GENERIC_SPECIFIC against LABEL itself n.s., Holm 0.309, adjusted value and share of gain withdrawn, do not cite as a result. No ACTIVATION against GENERIC_SPECIFIC contrast. |
| PC7 | Title: helps through specificity, not through surnames | ASSUMED, PARTIAL | Mediation was not tested. Title stronger than the abstract and CI. |
| PC8 | Effect robust in all three domains | MEASURED, CONFLICT | Results say robustness, limitations say exploratory at 8 briefs. Two registers. |
| PC9 | Judges blind, name ban 0/48 in both experiments | MEASURED, CONTRADICTED as to the denominator | Arithmetically 96 generations with a surname. Blindness to the label, not to behaviour. Audit only of the surname, not the framework and technique. |
| PC10 | Output length flat, 692 to 736 characters | MEASURED, CONFLICT | STATISTICS.md gives different exp6 numbers. One version wrong or counted differently without explanation. |
| PC11 | Holm on six contrasts set in advance | ASSUMED, CONFLICT | STATISTICS.md shows eight for exp6. No public preregistration, "pre-specified" is the authors' declaration. |
| PC12 | Two experiments set in advance, exp6 decides | ASSUMED, PARTIAL | The same briefs, control after exp5 results and criticism. Adaptive pilot, not an independent replication. |
| PC13 | A surname is a mnemonic for a human, not a model activation key | ASSUMED, UNKNOWN_SCOPE | Zero data about humans, zero activation measurement. An interpretive hypothesis stated too strongly. |
| PC14 | Materials archived, statistics regenerable | ASSUMED, CONFLICT | The text says at once "to be archived with a Zenodo DOI" and "Materials are archived". No DOI, version, manifest, WORKSPACE paths not self-contained. |
| PC15 | Earlier nulls are a ceiling artifact | ASSUMED, PARTIAL | Consistent with the data, unproven. The text in section 3.6 says this honestly, the introduction more strongly. |

## Heaviest attacks, blocking deposit

1. **Title and discussion stronger than the CI** (PC6, PC7). "Through
   Instruction Specificity, Not Expert Names", "helps no more than",
   "essentially all" with CI up to +0.75 and no equivalence at 0.5.
2. **No ACTIVATION against GENERIC_SPECIFIC contrast.** Mean
   difference +0.46 without CI, p and TOST. Non-significance is not transitive,
   and the heading needs precisely this comparison.
3. **Holm family six against eight.** Corrected p not reproducible
   from the manuscript, the choice of six looks like selection after the result.
4. **TOST and "pre-specified" without a document.** Margins only
   in the availability section, the statistical section does not mention them.
   Without a dated document, equivalence is a post hoc analysis.
5. **Numbers contradictory between documents.** Output length,
   ban denominator 48 against 96, formula 6x24x2=432, small divergences
   of CI and p. Undermines the claim of regenerable statistics.
6. **Deposit package not self-contained.** Three archiving statuses,
   no DOI and version, WORKSPACE paths, no manifest with hashes,
   .zenodo.json, CITATION.cff and LICENSE in the inventory from the notes.
7. **README contradictory with the paper** in two load-bearing places,
   the Polish version stronger in calibration and editorially broken,
   the decision on deposit language and AI authorship not recorded in the ledger.

## Repair list before deposit, sorted

Without new data, apart from recalculation from existing ones:

1. Recalculate one Holm family with the ACTIVATION against
   GENERIC_SPECIFIC contrast, CI, p and TOST, show the full table.
2. Reconcile all numbers with the analysis script: output length,
   ban denominator, call formula, exp5 CI and p. One version of the truth.
3. Bring the title and discussion down to the abstract's calibration: bounded
   non-detection, an effect up to +0.75 consistent with the data, without "essentially
   all" and without a causal "through".
4. Mark TOST as post hoc or attach a dated margin
   document. "Pre-specified" and "pre-registered" only with a register,
   otherwise the language of an internal declaration.
5. Add MDE or power for effects 0.3 and 0.5, a table per judge
   and per domain for exp6, one register per domain.
6. Exact prompts with word and token counts per condition and domain,
   or remove claims about matching and clean contrasts.
   Rename NAME_ONLY to person and work.
7. Package: relative paths, MANIFEST with hashes, Zenodo metadata,
   version, DOI or an explicit placeholder, one archiving status,
   rewritten README, a decision on the Polish version and deposit language.
8. Paulina's recorded decision on AI authorship in the contribution ledger,
   consistent in the manuscript, deposit and metadata.
9. A renewed redteam attack on the corrected version, fresh subagents,
   a verdict entry in the ledger next to the manuscript before deposit.

For a settled claim, beyond a pilot deposit: a preregistered
replication, fresh briefs, larger N, public model IDs, human
judges on task_quality.

## Where the skill helped, and where it was decoration

Helped for real:

- **The redteam gate with a denominator** forced three lenses and a FAIL
  verdict with a consequence, instead of a general "worth improving". The attacks
  about the 0.46/0.92 proportion and about the 6x24x2 formula came from querying,
  not from my reading.
- **The statistical layer** gave language and criteria: unit of
  inference brief, not calls, bounded non-detection, MDE,
  correction family named before analysis. Without it the audit would have ended
  at "small N".
- **The claim ledger** separated MEASURED from ASSUMED and showed that
  the strongest sentences of the text, PC6, PC7, PC13, do not have measurement status.
- **The AI authorship gate and deposit as a contract** caught formal
  package gaps that substantive reading does not see.

Decoration or weakness:

- **Subagent agreement** is not independent evidence, the same model,
  the same input notes. The gate counts attacks, not independence,
  and the denominator 51 inflates the impression, because the lenses overlap.
- **The skill recalculated nothing.** Without raw data and scripts
  the audit does not settle which version of the numbers is true. The gate
  detects a divergence, does not repair it.
- **Part of the attacks was already in the notes** from the morning reading. The redteam
  confirmed and sharpened, but did not discover most flaws from zero.
  The added value is the verdict, denominator and new arithmetic attacks,
  not detection itself.
- **The gate has no enforcement.** FAIL holds the deposit only if
  Paulina and the next session respect the entry. The ledger next to the manuscript
  does not yet exist, this report is material for it.
