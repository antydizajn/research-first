### Two night tests at the ceiling

One more check ran overnight, and then a harder one. Neither separated
the arms. That is the result, and it is less than their size suggests.

The first test held 600 exchanges in 2 waves. Each wave held 75 fictional
tasks with a source fragment attached, and each task ran in 4 arms, so
each wave held 300 exchanges and each arm held 150 exchanges across the
2 waves. The arms were a research instruction, a persona instruction, a
generic specificity instruction and a prose instruction. Every arm
received the source fragment in the prompt. Separate subagent sessions
ran the arms, all from 1 model family, and human labellers numbered 0.

All 4 arms hit the ceiling. Research scored 150 of 150, persona scored
150 of 150, generic specificity scored 150 of 150 and prose scored 150
of 150. The prose number needs its correction stated plainly, because an
earlier count put prose below the others. In the first wave, 9 answers
failed a keyword check, and on reading they were correct abstentions:
the fragment did not carry the answer, and the answers said so. In the
second wave prose scored 75 of 75 under the documented scorer. Counted
by meaning instead of by keyword, prose stands at 150 of 150 with the
rest. A further 300 synthetic exchanges exist beside this test. One
model scripted those exchanges, so they are not evidence and no number
from them enters this section.

The ceiling is the result, and it is also the limit. With the source in
every prompt, the task asked for work the fragment already carried, and
4 of 4 arms left no room above their score for a difference to show. The
test therefore shows no advantage of the research instruction over the
persona instruction, over generic specificity or over the prose
instruction. It also shows no disadvantage. A tie at the top of an easy
test is not evidence that the arms are equal on harder work. It is
evidence that this task set could not tell them apart.

So a second test removed the source from the prompt. It held 40 harder
tasks, each run in the same 4 arms, for 160 exchanges in 2 waves of 80.
The arms tied again. Research scored 40 of 40, persona scored 40 of 40,
generic specificity scored 40 of 40 and prose scored 40 of 40, with
every pairwise difference at 0.0 percentage points. The tasks were
still inside what the model already knew, so the ceiling moved and
stayed a ceiling. Human labellers again numbered 0, the expected
answers were surrogate labels written by the task author, and the arms,
the task author and the scorer all came from 1 model family. Shared
blind spots can raise every score together and press the differences
flat, and nothing in this design can rule that out.

The second test did measure one thing the first could not: cost. The
research arm made 48 tool calls and 43 retrieval events across its 40
exchanges, 1.20 tool calls and 1.08 retrieval events per correct answer,
and gained 0 correct answers for them, because there was no gain to be
had at the ceiling. The other 3 arms made 0 tool calls. In characters
per correct answer, generic specificity cost 542.93, research cost
621.28, persona cost 688.63 and prose cost 784.58. Characters are a
proxy, not tokens, and neither wall time nor tokens were recorded, so
the full cost account stays open and C9 stays undecided. What the
numbers do say is narrow: on tasks the model could already answer,
retrieval bought nothing and still sent the bill.

Both tests also fail to match the question they were meant to serve. Q0
in section 1 compares 3 orderings: research-first, persona-first and
prose-first. These tests ran 4 arms, because generic specificity
entered as a fourth arm. That fourth arm answers a narrower question
about detail without a named person, and it leaves Q0 itself untouched.
A deeper mismatch sits under the count. Research-first, as section 1
defines it, reads primary sources before drafting. In the first test
nobody read anything before drafting, because the source arrived inside
the prompt for all 4 arms. In the second test the research arm did
retrieve, but on tasks that needed no retrieval. What varied was
instruction wording and tool use, not the ordering of reading against
drafting on work where reading matters. Whoever calls either result a
test of the ordering credits the design with a mechanism it never
switched on.

Someone has already rated this text twice: 7.2 and 4.7. We do not know
who rated it, on what scale or by what rubric, because the material we
can cite does not say. Without a denominator the gap between the
ratings means nothing, at least nothing we can defend. We print both numbers
because hiding the lower one would flatter the text, and we argue from
neither.

The reading behind this article has a plain shortfall of the same kind.
We did not read 1000 pages cover to cover. Full texts were opened
across the night tranches, and the viewed fraction of each text was
partial, counted in lines viewed against lines extracted in each
tranche record. A page count built from that material would invent a
denominator, so no page total is claimed here. The reading gaps named
in Appendix A stand as they were.

Nothing in this section moves the gate. Completeness of the gate
registers stands at BLOCKED for 3 of 3 registers, and the latest PASS
in each register cites quoted evidence for 0 of 9 attacks, so no PASS
is claimed from them for this text either. The night tests add 600
exchanges, then 160 more, and 2 ceilings. They add no verdict, no full
price and no answer to Q0. The next test has to start below the
ceiling: tasks the model cannot answer from memory, a baseline that
leaves room to move, and labellers outside the model family. Until
then, research-first in this article remains what it was before the
night: a discipline we can describe, not an advantage we have measured.

A third check then changed the task pool instead of the arms. It held 16
fresh tasks about 2026 facts outside the model's memory, each run in the
same 4 arms, for 64 exchanges. The 3 arms without retrieval scored, on a
4-check rubric per task, 0.5469 for persona, 0.5781 for prose and 0.4219
for generic specificity. The best baseline therefore stood at 0.5781,
below the 0.85 ceiling gate frozen in the protocol, so this pool could
separate the arms and the earlier pools could not. The research arm, run
in a separate session with mandatory retrieval and no access to the gold
answers, scored 16 of 16 tasks in full. Its bill was 83 tool calls,
50 searches and 33 opened sources, which is 5.19 tool calls per correct
answer against 0 for every baseline arm. Read that gap with its limits
attached. The gold answers are surrogate labels from 1 session, human
labellers numbered 0, the 3 baseline arms were written in 1 session
before the gold was retrieved, and the tasks measure the bundle of
retrieval access plus the research instruction on fresh facts. They do
not isolate word order, and 16 tasks cannot carry a general claim. What
they do carry is narrower and still useful: when the answer is not in
memory, mandatory retrieval found it 16 times of 16, and guessing
without retrieval invented winners, titles, scores and exchange rates.
