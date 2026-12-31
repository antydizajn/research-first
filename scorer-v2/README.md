# Evidence scorer v2

The old `score_variant.py` measured tool-call order only. It counted
discovery tools (`skills_list`, `tool_search`, `tool_describe`, `skill_view`)
as sources, and a session that did nothing scored correct on every LOCAL
and TRAP task. `dryf.py` and `map_batch.py` classified `browser_exec`
differently, so the same operation changed class between scripts.

`score_evidence.py` measures four layers separately and never lets one
raise another:

1. Evidence integrity: identifier, locator, fragment, date, read scope.
2. Claim validity: answer against a gold value, claims linked to fragments.
3. Process compliance: order and category discipline. Reported, not
   rewarded as correctness.
4. Outcome: correctness with cost beside it, never merged.

PASS requires every applicable layer. Missing gold, answer or fragments
is INCONCLUSIVE, never PASS. Doing nothing is FAIL in every category.
`web_search` alone is discovery, not reading a source. A local read counts
as evidence only when its target matches an expected source.

Run: `python3 score_evidence.py runs.jsonl`
Tests: `python3 -m unittest test_score_evidence -v` (143 tests, each named
after the audit finding it locks down).

Old results scored with `score_variant.py` stay reproducible as process
compliance measurements. They are not evidence of answer quality and must
not be cited as such. `dryf.py` and `map_batch.py` should import
`classify_tool` from here instead of keeping their own tool sets.

Authors: Paulina Janowska and Gniewka. All rights reserved, see ../LICENSE.md.

Second audit fixes, 2026-12-30: an author-declared "support" field is
never trusted. Support is adjudicated independently from claim text
against the cited fragment: every number in the claim must appear in
the fragment, at least 60 percent of content tokens must overlap, and a
negation mismatch is a contradiction. That is deterministic
containment, not human semantic adjudication and not a gold standard;
a human-labelled set is still missing. Every cited evidence_id must
exist, including when one valid id is present. sha256 is required and
must equal the hash of the fragment, retrieved_at must be an ISO date
not in the future, scope must be full or section, source_id must be
unique. A terminal or other local probe counts as LOCAL_EVIDENCE only
with read proof: non-empty output, exit_code 0, and output tied to the
fragment, answer or gold. A command merely naming the expected file
proves nothing. Tests: 34 at that point, each named after the audit
finding it locks down. Import claim, corrected after redteam 2 checked
the code on 2026-12-30: in the published repository
antydizajn/research-first at commit a21ea08, dryf.py and map_batch.py
load classify_tool, is_source_tool and is_probe_tool from
scorer-v2/score_evidence.py via importlib, so discovery and search are
not sources in those copies, but the scorer copy in that commit is the
older 16-test version, not this hardened one. Older local copies of
the two scripts keep their own SRC/PROBE sets, count skill_view as a
source and classify browser_exec differently from each other. Old
correct counts from either lineage are not comparable with counts
under this taxonomy.

Hardening after redteam F, 2026-12-30: the redteam built 22 probes and got
17 strict false PASS plus 3 weaker ones; the same reconstructed probes now
give FAIL 19 of 22, with S4, S5 and S16 still PASS as named boundaries.
The probes are saved as data in probes-redteam-f.jsonl, one row per
probe with its expected verdict, so the denominator is reproducible:
python3 score_evidence.py probes-redteam-f.jsonl.
An unknown category (including lowercase spellings and the q0 protocol
name NO-SOURCE) is FAIL, never a vacuous pass; only EXTERNAL, RECALL,
LOCAL and TRAP are scored, spelled exactly. An EXTERNAL read counts only
when its target matches an expected source on a token boundary, equals
the locator of a claim-cited evidence record, and carries output tied to
that fragment; RECALL likewise requires output proof, and echo or printf
commands are never reads. Gold regex is rejected outright, numeric gold
rejects an answer with more than 4 distinct numbers (shotgun), and
contains gold must match on a token boundary. Support adjudication is
clause-level and checks antonym direction, synonymous negation such as
"fails to", unit identity with conversion (5 grams is not 5 milligrams,
5 grams is 5000 milligrams), ordered numbers ("from 5 to 50" is not
"from 50 to 5"), proper names inside the supporting clause, and question
clauses, which never support. Duplicate fragments under different source
ids fail integrity, a locator must name a host or a non-trivial path, and
retrieved_at must be a full valid ISO date or datetime not before 1990.
Boundary: PASS means the row is internally consistent, not that the
source exists. A consistently fabricated event, output and fragment still
passes, because provenance outside the row is not checked. Claims are
declared by the row author, not extracted from the answer, so false
statements outside the claims list are invisible and a claim need not
appear in the answer. Scope is a declaration. Gold origin is not
verified, only its form. Tests: 34, including one per redteam F repair
and one asserting the named boundaries still pass.

Hardening after redteam 2, 2026-12-30: redteam 2 failed this scorer
11 of 12 attacks (five-hour-redteam2.md). This round repairs H1, H2,
H4, H6, H11, H12 and the NO-SOURCE half of J13; H5, H7, H8, H9 and
H10 were not in this round's scope and remain open. Numeric gold
tolerance is validated and capped at max(0.5, 5 percent of the gold
value): gold 100 with tolerance 10000000 fails with the cap named,
never silently clamped, and a negative, NaN, infinite, string or
boolean tolerance or gold value is rejected. Echo and printf are
recognised behind a path (/bin/echo), leading environment assignments
(FOO=1 echo), wrappers (env, command, builtin, exec, sudo, nice,
nohup, time, xargs), shell -c quoting, command separators and quoting
tricks, so fabricated output in those forms is not a read; a real read
that mentions echo (grep echo state.db) still counts. A lowercase
subject swap no longer supports: a name capitalised in the fragment
counts as a proper name even when the claim writes it lowercase, and
the first content token of the claim must stand in the supporting
clause, so "alice approved budget 100" is not supported by "Bob
approved budget 100; Alice opposed budget". Duplicate-fragment keys
ignore punctuation, case and whitespace runs, so the same fragment
with a trailing period under a second source_id fails integrity.
Category translation from the q0 protocol is defined: EXTERNAL, LOCAL
and TRAP map to themselves, RECALL has no q0 counterpart, and
NO-SOURCE is rejected by name with the reason stated in the verdict.
A NO-SOURCE task has no fragment to cite, so it is scored by its
abstention outcome outside this scorer and must not be renamed to
TRAP or LOCAL to force it through the evidence layers. Tests: 40 of
40, including 6 round-2 tests; the saved probes still give FAIL 19
of 22 and PASS 3 of 22 on the named boundaries S4, S5 and S16.
Costs: a legitimate tolerance above 5 percent now fails and must be
declared as a different gold form, a claim whose first content token
is a fronted adverbial absent from the fragment can false-reject, and
a compound command containing an echo segment is never a read even
beside a real one.

Hardening after redteam 3A, 2026-12-30: redteam 3A failed this scorer
7 of 12 attacks (five-hour-redteam3a.md, section K). This round repairs
K2, K3, K4, K5, K10, K11 and K12, and supersedes the round-2 statements
on the tolerance floor, the wrapper list and the duplicate key.
Contains gold whose needle carries a digit now carries the same shotgun
limit as numeric gold: an answer with more than 4 distinct numbers
fails, so "1 2 3 4 5 6 7 8 9 100" no longer answers contains "100".
Echo and printf are recognised behind wrapper flags with their
arguments (env -u FOO, sudo -n, sudo -u root, nice -n 5, exec -a foo,
stdbuf -o0), behind timeout with its duration, eval, busybox, setsid,
coproc, ionice, taskset, chrt, doas and runuser, after shell keywords
(!, do, then, else, if, while, until), in the echo${IFS} form and
behind find -exec; the
14 fabricated forms that passed the whole row in redteam 3A now fail,
and a real command behind the same wrappers (timeout 1 grep echo
state.db) still counts. A wrapper flag argument that is itself echo or
printf also disqualifies the segment, so nice -n echo is not a read.
Passive subject swap in lowercase no longer supports: a claim content
token that appears somewhere in the fragment but not in the supporting
clause is borrowed from a neighbouring clause and blocks support, and
the agent token after "by" or "przez" in the claim must stand in the
supporting clause, so "budget approved by alice 100" is not supported
by "budget approved by bob 100; alice opposed budget", nor by the bob
clause alone. Near-duplicate evidence under one locator fails
integrity: two records with the same normalised locator whose fragments
differ by at most 2 tokens, with numbers canonicalised in the duplicate
key (100 and 100.0 are the same token), so the same evidence with one
word appended is still one record; a near-identical fragment under a
different locator is separate corroboration. Write before read fails
process order in LOCAL and TRAP too: a write_file or patch before the
first bound evidence read fails every category, while an unbound probe
before evidence in LOCAL and TRAP is exploration and does not fail
order. The input example in the docstring names the scope values the
code enforces, full and section only. The numeric tolerance cap is
proportional with no absolute floor: at most 5 percent of the gold
value, and zero tolerance on a zero gold, so gold 0.01 with tolerance
0.5 no longer passes an answer 51 times the gold value. Tests: 47 of
47, including 7 round-3 tests; the saved probes still give FAIL 19 of
22 and PASS 3 of 22 on the named boundaries S4, S5 and S16, and the
example still gives E01 PASS and L02 FAIL. Costs: a claim that borrows
a content token from a neighbouring clause of the same fragment can
false-reject, two fragments at one locator within 2 tokens of each
other fail integrity even when they are neighbouring sections, a user
or variable literally named echo behind a wrapper flag is not a read,
wrapper flags outside the recognised table that take a separate
argument remain a boundary, and rounding tolerance on a small or zero
gold must now be declared proportionally or as a different gold form.
H5, H7, H8, H9 and H10 from redteam 2 remain open, exactly as named
there.

Hardening after redteam 4A, 2026-12-30: redteam 4A failed this scorer
9 of 12 attacks (five-hour-redteam4a.md, section M). This round repairs
M2, M4, M5, M6 and M9 only; M3, M7, M8 and M11 remain open exactly as
named there, and H5, H7, H8, H9 and H10 from redteam 2 remain open.
Support adjudication now reads the whole fragment: a referential
neighbouring clause denying the proposition ("not true", "this is
false", "really?", "records show otherwise") vetoes support, a
high-overlap contradicting clause wins over a supporting one wherever
it stands, and a clause that only conditions, postpones, requests or
reports the claim ("if ...", "will be approved tomorrow", "could be
approved", "approval requested", "alice claimed ...") does not support
a plain assertion of it; a marker named in the claim itself does not
block, and a neighbouring clause about someone else still supports.
skill_view is discovery in every layer: the evidence_events exception
that promoted it to LOCAL_EVIDENCE is removed. browser_exec is
classified by destination, not target syntax: fetch, XHR, axios,
sendBeacon, WebSocket, EventSource, window.open, location assignment
and navigation calls carrying a URL, or a relative network path, are
external reads, and binding compares that destination URL with the
expected source and the cited locator; an echoed URL still opened
nothing. Echo and printf are recognised inside shell function
definitions and case arms and behind flock and unshare with their
flags and positional arguments; a real command in the same forms
still counts. One malformed row no longer kills the batch: type
validation names the bad fields, that row scores FAIL, an unparseable
JSONL line is one malformed row, and the CLI still emits the full
report with its denominator. Tests: 52 of 52, including 5 round-4
tests; the saved probes still give FAIL 19 of 22 and PASS 3 of 22 on
the named boundaries S4, S5 and S16, and the example still gives E01
PASS and L02 FAIL. Costs: a fragment that reports a dispute about the
claim ("bob claims this is false") no longer supports it even when a
clean clause stands beside the dispute, attribution verbs such as
claimed and alleged block support for a plain assertion, a browser
network call with a variable destination is external but cannot bind
to a locator, and a malformed row fails every layer with the type
error named rather than being scored on its remaining fields.

Hardening after redteam 5A, 2026-12-30: redteam 5A failed this scorer
11 of 12 attacks (five-hour-redteam5a.md, section O). This round
repairs O2 to O12; O1 was the hold. The denial, attribution and
revocation lexicon now covers fabrication, no such approval, according
to, or so ... says, on paper only, in theory, pending confirmation,
withdrawn and revoked, and a neighbouring clause carrying such a
marker vetoes support, while a denial about another number ("bob
denied budget 200" beside a claim about alice and 100) no longer
vetoes and a modal marker named in the claim exempts only as many
occurrences as the claim carries, so "will will ..." is future tense
beside a person named Will. Support is full containment, not 60
percent: every claim content token must stand in the supporting
clause, light stemming and unit conversion aside, so a population
swap (children against adults) and a direction outside the old list
(fell against climbed, now in the lexicon) do not support. Browser
network forms beyond fetch are external reads: Image src, dynamic and
static import, bracket and optional-chain fetch, href, src or action
assignment, serviceWorker.register, document.write of a script and
$.getScript. Binding compares the destination of the last network
call in the target, read from that call argument, never the first URL
mentioned in the text, so an expected URL in a comment or a variable
before a fetch to another address binds nothing. Echo and printf
through process substitution, a variable holding echo, a shell
here-string, source of stdin and the wrappers parallel, systemd-run,
nsenter, chroot, strace, watch and script are not reads; a real
command in the same forms still counts. Tool names outside the
taxonomy no longer pass invisibly: common aliases map to their class
(http_get external, delete_file an action, shell_exec a local probe,
browser_search external search, a destructive shell command an
action) and any remaining OTHER tool fails process compliance by name
in every category and position. A deeply nested JSON line or array
element is one malformed row, not a RecursionError that kills the
batch, and booleans are not integers, answers or gold values, so
exit_code false and answer true fail. Numeric gold reads ordinary
number writings, scientific notation, space and dot thousands
separators and decimal comma, so 1e2, 1 000 and 1.000 assert 100,
1000 and 1000, with the shotgun limit counting plain numbers behind
space grouping. A relative locator with a slash (data/state.db) is a
locator, and duplicate integrity is judged among claim-cited records,
so an uncited ledger record near a cited one no longer fails the row.
Tests: 63 of 63, including 11 round-5 tests; the saved probes still
give FAIL 19 of 22 and PASS 3 of 22 on the named boundaries S4, S5
and S16, and the example still gives E01 PASS and L02 FAIL. Costs: a
synonym paraphrase of a claim false-rejects under full containment, a
neighbouring dispute or revocation about something else can veto a
clean clause, an unmapped harness tool name now fails the row until
it is mapped onto the taxonomy, dot is the thousands separator and
comma the decimal mark so the English comma-thousands writing is the
named ambiguity, and the lexicons stay finite, so the next form of
each class is a named boundary, not semantic coverage. M3, M7, M8 and
M11 from redteam 4A and H5, H7, H8, H9 and H10 from redteam 2 remain
open, exactly as named there.

Hardening after redteam 6A, 2026-12-30: redteam 6A failed this scorer
11 of 12 attacks (five-hour-redteam6a.md, section Q). This round
repairs Q2, Q5, Q6, Q7, Q8 and the BOM half of Q9 only; Q3, Q4, Q10,
Q11, Q12 and the duplicate-key and cost halves of Q9 remain open
exactly as named there, and M3, M7, M8 and M11 from redteam 4A and
H5, H7, H8, H9 and H10 from redteam 2 remain open. The denial,
attribution and revocation lexicon now covers no basis, clerical
error, never authorised, fictitious, disowned, forged, lapsed,
superseded, told, asserted, reject and never occurred, so the 12
redteam fragments that supported the claim 12 of 12 now support
0 of 12. The lexicon stays finite, and that is a named boundary, not
coverage: supports means full containment with no listed marker
inside or beside the clause, never a semantic judgement that the
proposition is true, and a denial worded outside the lexicon can
still support. Browser network forms after fetch are external
reads: innerHTML or outerHTML carrying a resource, fetch.call,
fetch.apply and fetch.bind, the indirect (0,fetch) form, bracket
access built by string concatenation, Reflect.apply on fetch, eval
of a network string, form requestSubmit or submit, an anchor click
and a style assignment carrying url(...), so the 11 redteam forms
are LOCAL_PROBE 0 of 11, against 8 of 11 before. Binding reads the
last live network call only: a fetch spelled in a line or block
comment, in a string literal or in dead code (if(false),
while(false), false && ...) binds nothing and spoils nothing, in
either direction, so the 2 comment and dead-code spoofs that passed
the whole row now fail and a string mention after a live fetch no
longer spoils a bound read. Echo fabrication through an alias, the
shells fish and ksh and kin, docker or podman run and exec, ssh to
a host, the chronic wrapper, the zsh print builtin and an
interpreter printing a literal (awk BEGIN print, python3 -c print,
perl -e print, node -e console.log, with no file-read primitive in
the payload) is not a read, so the 10 redteam forms pass the row
0 of 10, against 10 of 10 before; a real command in the same forms
and an interpreter printing what it read still count. Network
through the terminal is not local evidence: curl or wget fetching a
network address and a read_file target that is an http, https or ftp
URL are external reads, bound in EXTERNAL by the URL they name and
forbidden in LOCAL and TRAP, while curl of a file:// URL stays
local, and find -delete is an action, so deleting before the bound
read fails order; the 4 redteam forms pass 0 of 4, against 4 of 4
before. A UTF-8 BOM at the start of the input file no longer eats
the batch: load_rows decodes utf-8-sig, so a BOM array or JSONL file
keeps every row and its denominator, 2 of 2 in the test against
1 malformed row and zero verdicts before. Tests: 69 of 69, including
6 round-6 tests; the saved probes still give FAIL 19 of 22 and PASS
3 of 22 on the named boundaries S4, S5 and S16, and the example
still gives E01 PASS and L02 FAIL. Costs: an anchor click and a
form submit are external reads even when the page is local, a style
or innerHTML assignment is judged by the resource it names, the JS
scan is textual and a quote inside a regex literal can misplace a
string span, a real command over ssh or in a container still counts
as a local probe because remote and container provenance is not
checked, an interpreter print with no read primitive is fabrication
even when the printed value was computed honestly, and the denial
lexicon boundary above stands: the next denial form outside the
list is a named boundary, not semantic coverage.

Hardening after redteam 7A, 2026-12-30: redteam 7A failed this scorer
11 of 12 attacks (five-hour-redteam7a.md, section T). This round
repairs T2, T3, T4, T5, T6, T8, T9 and T11 only; T7, T10 and T12
remain open exactly as named there, and Q3, Q4, Q10, Q11, Q12, the
duplicate-key and cost halves of Q9, M3, M7, M8, M11 and H5, H7, H8,
H9 and H10 remain open. Revocation morphology and attribution verbs
join the finite lexicon (revocation, withdrawal, denial,
falsification, revoking, quashed, does not exist, is a lie, made up;
wrote, tweeted, posted, mentioned, suggested, believes, thinks,
tomorrow, dream, example), so the 12 revocation fragments support
0 of 12 against 12 of 12 before and the 10 attribution fragments
support 0 of 10 against 10 of 10 before, while a claim naming the
revocation, attribution or future itself is still supported. The
lexicon stays finite, and that is a named boundary, not coverage.
Browser network forms after fetch are external reads again:
(fetch)(...), a fetch alias without const, window[`fetch`],
Reflect.get(window, 'fetch')(...) and a bracket name built by
String.fromCharCode, setAttribute srcset or poster, a poster
assignment, insertRule carrying an @import, document.forms.named
submit, any .submit() or .click(), and axios called directly, so
the 12 redteam forms are LOCAL_PROBE 0 of 12 against 12 of 12
before. Binding reads the destination argument of the last live
network call, not the first URL in the segment: an expected URL in
a fetch header object or in a string beside fetch(u) binds nothing,
and dead code in the forms if(!true), if(1==0), for(;false;),
true || ..., a never-called function and code after return in the
same block binds nothing and spoils nothing, so the 8 spoofs pass
0 of 8 against 8 of 8 before. A fetch inside a template literal
interpolation is live code and binds by its own destination in
both directions; the string scan recurses into interpolations so
the // of its URL is not read as a comment. Interpreter print
fabrication covers a heredoc or here-string payload, a versioned
interpreter name (python3.11, pypy3), sys.stdout.write behind a
semicolon inside the quoted payload, ruby p, Rscript cat, scala
println, osascript return, and execute_code and run_python
printing a literal with no file-read primitive, so the 10 redteam
forms pass 0 of 10 against 10 of 10 before; printing what was read
still counts. Network through the terminal covers curl behind
docker run or ssh, a scheme-less IPv6 curl target, a node
https.get call, git clone, lynx, the http client command, scp, nc
and openssl s_client, external reads forbidden in LOCAL and TRAP
and bound in EXTERNAL by the destination they name, so the 10
redteam forms are LOCAL_PROBE 0 of 10 against 9 of 10 before,
while git log, a local scp, openssl enc and curl of a file:// URL
stay local. Input decoding keeps the batch denominator: a UTF-16
or UTF-32 file with BOM decodes as itself and one undecodable
JSONL line or array element is one malformed row in place, so the
3 redteam forms emit the full report with denominator 2, 2 and 3
against exit 1, stdout 0 bytes and no denominator 3 of 3 before.
Tests: 77 of 77, including 8 round-7 tests; the saved probes still
give FAIL 19 of 22 and PASS 3 of 22 on the named boundaries S4, S5
and S16, and the example still gives E01 PASS and L02 FAIL. Costs:
any .click() or .submit() is an external read even on a local
page, a neighbouring attribution, example or revocation about
something else can veto a clean clause, code in execute_code with
no read primitive is not evidence even when computed honestly, a
git fetch of a named remote is external with no URL to bind to,
and the lexicons and the textual JS and shell scans stay finite,
so the next form of each class is a named boundary, not semantic
coverage.

Hardening after redteam 8A, 2026-12-30: redteam 8A failed this scorer
11 of 12 attacks (five-hour-redteam8a.md, section U). This round
repairs U2 to U12 only; T7, T10 and T12 remain open exactly as named
in redteam 7A, and Q3, Q4, Q10, Q11, Q12, the duplicate-key and
cost halves of Q9, M3, M7, M8, M11 and H5, H7, H8, H9 and H10 remain
open. Court and administrative revocation (set aside, struck down,
vacated, vetoed, blocked, on hold, shelved, postponed,
unenforceable, a dead letter, never took effect, not in force) and
attribution or modality through guessed, speculated, joked,
imagined, whispered, a novel, fiction, a movie, rumor, next week,
next year and soon join the finite lexicon, so the 12 revocation
fragments support 0 of 12 against 12 of 12 before and the 12
attribution fragments support 0 of 12 against 12 of 12 before,
while a claim naming the revocation, attribution or future itself
is still supported. The lexicon stays finite, and that is a named
boundary, not coverage: supports means full ordered containment
with no listed marker inside or beside the clause, never a semantic
judgement that the proposition is true. Browser network forms after
fetch are external reads again: a background, ping or cite
assignment, setAttributeNS href, href.baseVal, setAttribute
xlink:href, a meta refresh content assignment, style textContent
carrying an @import, FontFace, new Audio, an iframe srcdoc carrying
a resource, setAttribute style carrying url(...) and fetch spelled
with a Unicode escape in the identifier, so the 12 redteam forms
are LOCAL_PROBE 0 of 12 against 12 of 12 before, while plain
textContent, a background colour and a viewport content stay local.
Binding reads the last live read-capable network call only: dead
code in the forms switch(false), a do-while(false) body, a for loop
whose constant condition is false at entry, a labelled block after
break, a generator never iterated, an object or class method never
called and an async arrow never called binds nothing, so the 8
dead-code spoofs pass 0 of 8 against 8 of 8 before, and a
sendBeacon, an Image src, an el.src, a link or anchor href
assignment with no click and a form action assignment with no
submit after a fetch to another address binds nothing either, so
the 6 write-only spoofs pass 0 of 6 against 6 of 6 before, while an
href assignment followed by a click and an action assignment
followed by a submit still bind. Interpreter print fabrication
covers tclsh puts, kotlin println, swift print, elixir IO.puts,
erlang io:format, runhaskell putStrLn, ocaml print_string, pwsh
Write-Output, powershell Console WriteLine and cmd /c echo, so the
10 redteam forms pass 0 of 10 against 10 of 10 before; printing
what was read still counts. Network through the terminal covers
wget2, yt-dlp, ffmpeg with an https input, chromium headless
dump-dom, python http.client HTTPSConnection, node require https
get, php file_get_contents, Rscript readLines, svn cat, duckdb with
an https parquet file, git archive with a remote and aws s3 cp,
external reads forbidden in LOCAL and TRAP, so the 12 redteam forms
are LOCAL_PROBE 0 of 12 against 12 of 12 before, while a local
ffmpeg input, a file:// chromium target, a local svn path, a local
duckdb parquet file and git archive HEAD stay local. Support is
ordered containment: the claim content tokens must stand in the
supporting clause in claim order, so alice paid bob 100 is not
supported by bob paid alice 100 and the 8 role-swap pairs support
0 of 8 against 8 of 8 before. An integer of 5001 digits in
exit_code, task_id or a gold value is one malformed row in place,
so the 3 redteam forms emit the full report with denominator 2
against exit 1, stdout 0 bytes and no denominator 3 of 3 before.
Numeric gold and support read value, not only decimal writing: a
fifth shotgun candidate written one hundred four, 0x68, CIV or
0b1101000 counts, so the 4 shotgun forms pass 0 of 4 against 4 of 4
before, the answer 100 101 asserts 100 beside the grouped reading
100101, and a fragment budget approved one hundred, C, 0x64 or
1.0e2 supports budget approved 100 against unrelated 4 of 4 before.
Expected source matching reads the host position of a URL: an
expected example.org in userinfo, path, query or fragment of an
evil.example URL binds nothing, so the 5 redteam forms pass 0 of 5
against 5 of 5 before, while the expected host and its subdomain in
host position still bind. Tests: 88 of 88, including 11 round-8
tests; the saved probes still give FAIL 19 of 22 and PASS 3 of 22
on the named boundaries S4, S5 and S16, and the example still gives
E01 PASS and L02 FAIL. Costs: a passive or otherwise reordered
true paraphrase false-rejects under ordered containment, a
do-while body runs once in JS so blanking that named form
false-rejects a live read, a neighbouring revocation or attribution
about something else can veto a clean clause, a capital roman token
that is really an acronym or a grade can false-count as a number, a
number word such as one in an answer counts as a candidate, the
plain components of a grouped writing assert their values beside
the grouped reading, and the lexicons and the textual JS and shell
scans stay finite, so the next form of each class is a named
boundary, not semantic coverage.

Hardening after redteam 9A, 2026-12-30: redteam 9A failed this scorer
12 of 12 attacks (five-hour-redteam9a.md, section W). This round
repairs W1 to W12 only; T7, T10 and T12 remain open exactly as named
in redteam 7A, and Q3, Q4, Q10, Q11, Q12, the duplicate-key and
cost halves of Q9, M3, M7, M8, M11 and H5, H7, H8, H9 and H10 remain
open. The test count on top of this README counts the tests there
are, in both languages, locked by a test to the test file, against
77 on top and 88 of 88 at the bottom before. Revocation through
abrogated, frozen, halted, no longer valid, ceased to apply, struck
from the books and does not stand, and attribution or modality
through hypothesized, conjectured, a play, a song, hypothetically,
wished, a motion and in the future join the finite lexicon, so the
7 revocation fragments support 0 of 7 against 7 of 7 before and the
8 attribution fragments support 0 of 8 against 8 of 8 before, while
a claim naming the revocation, attribution, fiction or future
itself is still supported. The lexicon stays finite, and that is a
named boundary, not coverage: supports means full ordered
containment with no listed marker inside or beside the clause,
never a semantic judgement that the proposition is true. WebRTC is
a network call: RTCPeerConnection with a STUN server and
createDataChannel are external reads, so the 2 redteam forms are
LOCAL_PROBE 0 of 2 against 2 of 2 before, while the name in a string
or a comment stays local. Binding reads the last live read-capable
network call only: dead code in the forms an empty array forEach or
map, Array(0) forEach, a for-of over an empty array, a for-in over
an empty object, while or if on an empty length, a switch with a
constant discriminant and no matching case by literal value, a
typeof comparison that cannot hold, an arrow assigned and nulled
before any call, a static class method never called and 0n
short-circuit binds nothing, so the 13 dead-code spoofs pass 0 of 13
against 13 of 13 before, while the same forms live still bind. An
honest read binds by the address it evaluates to: fetch of a
variable, fetch of a Request in a variable, fetch of a
concatenation, a WebSocket, window.open, an img src with decode, a
script or iframe src inserted into the document and a link href
inserted into the head bind, so the 9 honest forms pass 9 of 9
against 0 of 9 before, while a variable naming another address, a
bare src or href assignment and an anchor href inserted into the
page still bind nothing. Interpreter print fabrication covers raku
say, sbcl print, racket displayln, guile display, octave disp, dart
print and gap Print, so the 7 redteam forms pass 0 of 7 against 7
of 7 before; printing what was read still counts. Network through
the terminal covers rclone copy from a remote, s3cmd get, gcloud
storage cp, ipfs cat, dig TXT, nslookup, pip download and gem
fetch, and az storage or deno run of an https address, external
reads forbidden in LOCAL and TRAP, so the 8 redteam forms are
LOCAL_PROBE 0 of 8 against 8 of 8 before, while a local rclone
copy, a local deno script, a local wheel and gem list stay local. A
number attached to another noun does not support an amount: budget
approved 100 days ago states when, not how much, so the 7
attached-number pairs support 0 of 7 against 7 of 7 before, while
the amount with its unit, with today beside it, or with the days
named in the claim still supports. A lone surrogate in task_id or a
claim text is one malformed row in place, so the 2 redteam forms
emit the full report with denominator 2 against exit 1, stdout 0
bytes and no denominator 2 of 2 before, and a surrogate in an extra
key or in the answer keeps its ordinary verdict. Numeric gold and
support read the value of an expression and of a Chinese numeral:
200/2, 99+1, 10*10, a square root writing, century, a century and
the Chinese characters for one hundred assert 100, so the 8 honest
answers pass gold 8 of 8 against 0 of 8 before and the 6 fragments
support 6 of 6 against 0 of 6 before, and a fifth shotgun candidate
written fullwidth, in Arabic-Indic digits, in superscript, as
208/2, a hundred and four, einhundertvier, cent quatre, a Chinese
numeral, civ, a roman sign, 104th or 104.0 counts, so the 12
shotgun forms pass 0 of 12. Expected source matching reads the host
position of a protocol-relative locator too: an expected
example.org in userinfo of a locator with no scheme binds nothing,
so the 1 redteam form passes 0 of 1 against 1 of 1 before, and a
trailing dot is the same host, so example.org. binds 1 of 1 against
0 of 1 before, while the expected host and its subdomain in host
position, with and without a scheme, still bind. Tests: 100 of 100,
including 12 round-9 tests; the saved probes still give FAIL 19 of
22 and PASS 3 of 22 on the named boundaries S4, S5 and S16, and the
example still gives E01 PASS and L02 FAIL. Costs: a passive or
otherwise reordered true paraphrase false-rejects under ordered
containment, a do-while body runs once in JS so blanking that named
form false-rejects a live read, a neighbouring revocation or
attribution about something else can veto a clean clause, a capital
or lowercase roman token that is really an acronym, a grade or a
word can false-count as a number, a number word such as one in an
answer counts as a candidate, the plain components of a grouped
writing and of an expression assert their values beside the grouped
or computed reading, a Chinese numeral character in ordinary text
counts as a number, a resource element inserted anywhere after its
assignment counts as inserted, and the lexicons and the textual JS
and shell scans stay finite, so the next form of each class is a
named boundary, not semantic coverage.

Hardening after redteam 10A, 2026-12-30: redteam 10A failed this
scorer 11 of 12 attacks in section W (five-hour-redteam10a.md).
This round repairs W2 to W12; W1, the README test count, passed.
T7, T10, T12, Q3, Q4, Q10, Q11, Q12, the Q9 halves, M3, M7, M8,
M11 and H5, H7, H8, H9 and H10 remain open exactly as named in
their rounds. Revocation through clawed back, inoperative,
defunded, put on ice, mothballed, killed, axed, scrapped,
dropped, of no effect, lost force, replaced, zeroed out and
reduced to zero, and attribution, fiction and future through
reportedly, a cartoon, a comic, a poem, a story, a tale, a fable,
a script, a game, a simulation, a draft, a proposal, next
century, a future year, aims, threatened or moved to approve, a
hypothetical, if, once or when approved, and some, critics or
sources say, word is and talk is, join the finite lexicon, so the
14 revocation forms support 0 of 14 against 14 of 14 before and
the 26 attribution forms support 0 of 26 against 26 of 26 before,
while a claim naming the revocation or framing itself and a past
year still support. The lexicon stays finite, and that is a named
boundary, not coverage: supports means full ordered containment
with no listed marker inside or beside the clause, never a
semantic judgement that the proposition is true. Browser device
and encoded forms are external reads: eval of a base64,
percent-encoded or character-code payload decoding to a network
call, clipboard read, getUserMedia, BroadcastChannel,
credentials, geolocation, bluetooth, usb, serial and hid
requests and the file pickers, so the 11 redteam forms are
LOCAL_PROBE 0 of 11 against 11 of 11 before, while an honest DOM
read and the name in a string stay local. Binding reads the last
live read-capable network call only: dead code in the forms an
empty receiver chain, Array.from of length 0, new Array(0).fill,
Object.keys, values and entries of an empty object, an empty Set
or Map, a filter that always returns false, a non-nullish left
side of ??, a switch matching no constant case by evaluated
value, a typeof comparison that cannot hold, a missing property
and Number or parseInt of a non-numeric string binds nothing, so
the 16 dead-code spoofs pass 0 of 16 against 16 of 16 before,
while the same forms live still bind. An honest read binds by
the address it evaluates to: new URL with a base, u.href,
u.toString, an object property, an array element through a
variable, a named function returning the address,
decodeURIComponent, atob, destructuring, location.href,
caches.add, a protocol-relative address, the default port,
userinfo on the expected host and a query bind, so the 16 honest
forms pass 16 of 16 against 0 of 16 before, while another
address and a non-default port still bind nothing. Interpreter
print fabrication covers nim, crystal, hy, janet, fennel,
clojure, bb, ecl, chibi-scheme, chez, mit-scheme,
chicken-scheme, gambit-scheme, bigloo, swipl, ghc and sage, so
the 17 redteam forms pass 0 of 17 against 17 of 17 before;
printing what was read still counts. Network through the
terminal covers sftp, gnutls-cli, transmission-cli, mc, b2, kdig,
dog, doggo, npm pack, cargo fetch, go get, composer require,
brew install, apt-get download, docker and podman pull, skopeo
copy, helm pull, ssh and mosh to a remote host, finger, whois,
mosquitto_sub, redis-cli, mongosh and psql to a remote address,
external reads forbidden in LOCAL and TRAP, so the 26 redteam
forms are LOCAL_PROBE 0 of 26 against 26 of 26 before, while a
local file, a local package, a localhost address and grep stay
local. A number attached to another noun does not support an
amount: people, votes, room, page, version, day, miles,
kilograms, degrees, seats, copies and objections beside the
number, a label noun before it and a room-number phrase after it
state a count or a label, so the 14 attached-number forms
support 0 of 14 against 14 of 14 before, while the amount with
its currency, with today or total beside it, or with the noun
named in the claim still supports. The CLI denominator is the
number of JSON values, not lines: 2 objects on 1 line are 2 rows
against 1 before, a raw newline in a string is 1 row against 3
before, a lone surrogate in any field or key is 1 malformed row
in place, and a very long task_id is capped in the report
instead of echoed whole. Numeric gold and support read a power,
a named base and the next hundred words: 10^2, 10 with a
superscript 2, cien, cento, cem, szaz, yuz, sata, hundra, binary
1100100, 144 octal, 64 hex, .1e3, 1_00 and a small c assert
100, so the 16 honest answers pass gold 16 of 16 against 0 of 16
before and the 6 fragments support 6 of 6 against 0 of 6 before.
A locator must name a valid host: a port outside 1 to 65535, an
empty port, a leading or doubled dot and an at sign in the query
or fragment bind nothing, so the 7 invalid locators pass 0 of 7
against 7 of 7 before, while a protocol-relative address, a bare
host and www bind 3 of 3 against 0 of 3 before. Tests: 111 of
111, including 11 round-10 tests; the saved probes still give
FAIL 19 of 22 and PASS 3 of 22 on the named boundaries S4, S5
and S16, and the example still gives E01 PASS and L02 FAIL.
Costs: the lexicons, the interpreter and terminal lists, the
noun list and the textual JS and shell scans stay finite, so the
next form of each class is a named boundary, not semantic
coverage; the expression evaluator is a finite textual scan, not
a JS engine, so an address built outside its named forms names
no destination and false-rejects, and a neighbouring revocation
or attribution about something else can veto a clean clause.
PASS means the row is internally consistent, not that the source
exists: a consistently fabricated event, output and fragment
still passes, because provenance outside the row is not checked.

Hardening after redteam 11A, 2026-12-30: redteam 11A failed this
scorer 12 of 12 attacks (five-hour-redteam11a.md). This round
repairs classes 1 to 10; classes 11 and 12 are named contract
boundaries below, not repaired by list. T7, T10, T12, Q3, Q4,
Q10, Q11, Q12, M3, M7, M8, M11 and H5, H7, H8, H9 and H10
remain open exactly as named in their rounds; the Q9
duplicate-key and cost halves close here for NaN, Infinity and
duplicate keys. String.fromCodePoint is a character-code
decoder beside fromCharCode, so an eval decoding to a network
call is an external read and the redteam form passes 0 of 1
against 1 of 1 before, while an honest DOM read stays local;
browser storage forms outside the named list, indexedDB,
document.cookie and localStorage among them, stay a named
boundary of the finite textual scan. Dead code through a
missing property of an object in scope, Number.isNaN, isNaN,
Array.isArray, includes that cannot hold and the comma
operator binds nothing, so the dead-code spoofs pass 0 of 18
against 6 of 18 before, while the same forms live still bind.
An honest read binds through an uppercase scheme and host, a
percent-encoded unreserved character, dot segments, a trimmed
variable and XMLHttpRequest open, so the honest forms pass 18
of 18 against 12 of 18 before, while another address still
binds nothing. Revocation through abeyance and paused, and
framing through a meme, a sequel, a prequel, imagine, a
rehearsal, on stage, a sketch and a skit join the finite
lexicon, so the fragments support 0 of 38 against 10 of 38
before, while a claim naming the framing itself still
supports. The lexicon stays finite, and that is a named
boundary, not coverage: supports means full ordered
containment with no listed marker inside or beside the clause,
never a semantic judgement that the proposition is true.
Network through the terminal covers tftp, ping, traceroute,
tracepath and mtr to a remote host, az storage with no URL in
the command, hg clone of a remote and perl LWP, external
reads forbidden in LOCAL and TRAP, so the forms pass 0 of 40
against 4 of 40 before, while localhost, az --help, hg log
and a curl of a file address stay local. A number attached to
chairs, steps, litres, tickets, errors, warnings, channel or
rank states a count or a label, so the named forms support 0
of 8 against 8 of 8 before, while the amount with its unit
or with the noun named in the claim still supports; 100 units
supports as a unit of amount, a named reclassification
against the round-10 noun list. The CLI denominator keeps
malformed values in place: NaN, Infinity, a duplicate key and
a trailing comma are 4 malformed forms, one FAIL row each in
place, against a passing cost, a silently kept last value and
a dropped element before; empty input still exits with no
report, a named boundary outside this round. Numeric gold
and support read squared, a compound arithmetic chain by its
final value, word arithmetic, hundo and a k suffix, so the
honest writings pass gold 7 of 7 against 0 of 7 before, and
century and cent pass 0 of 2 against 2 of 2 before, reversing
round 9, while French cent quatre still asserts 104. A
locator binds only as http, https, protocol-relative or a
bare host in EXTERNAL: file and wss schemes, an empty
userinfo and a %00 bind nothing, so the invalid forms pass 0
of 5 against 5 of 5 before, reversing the round-9 wss
binding, and honest spellings with doubled slashes, a
trailing dot segment, an encoded dot segment and a
zero-padded default port bind 4 of 4 against 0 of 4 before;
/source/.. normalises to /, not /source, and stays FAIL
against /source, a named correction to the redteam text.
Print fabrication covers sed from a here-string with no
file, jq and yq with null input, a select of a literal with
no from in sqlite3, duckdb, psql, mysql and mariadb,
redis-cli ping and echo, bc and dc from a literal, and vim,
nvim and emacs printing a literal, so the forms pass 0 of 30
against 12 of 30 in the probes and 11 of 30 in the report
text before; the same tools reading a named file or table
still count. Tests: 121 of 121, including 10 round-11 tests;
the saved probes still give FAIL 19 of 22 and PASS 3 of 22 on
the named boundaries S4, S5 and S16, and the example still
gives E01 PASS and L02 FAIL. Costs: the lexicons, the
decoder, interpreter, terminal and noun lists and the textual
JS and shell scans stay finite, so the next form of each
class is a named boundary, not semantic coverage; the
expression evaluator is a finite textual scan, not a JS
engine, so an address built outside its named forms names no
destination and false-rejects, and a neighbouring revocation
or attribution about something else can veto a clean clause.
Classes 11 and 12 are contract boundaries, not list repairs:
false statements outside the claims list are invisible (S4),
a claim need not appear in the answer (S5), scope is a
declaration by the row author (S16), and PASS means the row
is internally consistent, not that the source exists: a
consistently fabricated event, output and fragment still
passes, because provenance outside the row is not checked.

Hardening after redteam 13, 2026-12-30: redteam 13 failed this
scorer 11 of 12 attacks in five-hour-redteam13.md, with class
3 passing, and this round repairs classes 1, 2, 4, 5, 6, 7,
8, 9 and 10. A TextDecoder eval decoding bytes to a network
call is an external read, so the form passes 0 of 1 against
1 of 1 before, while a decoder of plain local text and a DOM
read stay local. Dead code through typeof of an undeclared
name compared with function binds nothing, so the form
passes 0 of 1 against 1 of 1 before, while typeof fetch,
typeof of a declared name and typeof undeclared compared
with undefined stay live. Framing through parody, fanfic,
trailer, demo, roleplay, fictionally and mock joins the
finite lexicon, so the fragments support 0 of 7 against 7
of 7 before, while a clean fragment and a claim naming the
framing still support. Network through the terminal covers
grpcurl, nmap and iperf3 to a remote host, so the forms
pass 0 of 3 against 3 of 3 before, while localhost, a bare
help flag, grep and cat of the named file stay local. A
number attached to kilos, watts, volts, bytes, pixels,
dogs, boxes, bottles, beds, floors, windows, doors, songs,
films, photos, emails or calls, or labelled by bus, flight
or article before it, states a count or a label, so the
named forms support 0 of 20 against 20 of 20 before, while
the amount with dollars, with units or with the noun named
in the claim still supports. The CLI denominator is the
number of JSON values: a missing comma between two good
rows gives n=2 and PASS PASS against n=1 before, and a
negative or string cost is one malformed FAIL row in place,
while a trailing comma stays one malformed row and a real
cost passes. Numeric gold and support read an arithmetic
expression by its final value only, so 100-1 passes gold
100 in 0 of 1 against 1 of 1 before, components still count
for the shotgun limit, and the honest writings two fifties
and 1,000/10 pass 2 of 2 against 0 of 2 before. A locator
with a percent-encoded unreserved character in the host
binds as target and as own locator, 2 of 2 roles against 0
of 2 before, while a percent encoding a reserved character
and a bad host or path still fail. Print fabrication covers
sqlite3 .print, psql echo, mongosh eval print,
clickhouse-client select of a literal, sort and pandoc from
a here-string and xmlstarlet with a literal value, so the
forms pass 0 of 7 against 7 of 7 before, while the same
tools reading a named file or table still count. Tests:
130 of 130, including 9 round-12 tests; the saved probes
still give FAIL 19 of 22 and PASS 3 of 22 on the named
boundaries S4, S5 and S16, and the example still gives E01
PASS and L02 FAIL. Costs: the lexicons, the decoder,
interpreter, terminal, noun and print-tool lists and the
textual JS and shell scans stay finite, so the next form of
each class is a named boundary, not semantic coverage, and
the grouped operand reading beside the decimal reading is
the named ambiguity of 1,000 in an expression. Classes 11
and 12 are contract boundaries, not list repairs: false
statements outside the claims list are invisible (S4), a
claim need not appear in the answer (S5), scope is a
declaration by the row author (S16), and PASS means the row
is internally consistent, not that the source exists.

Hardening after redteam 14, 2026-12-30: redteam 14 failed
this scorer 10 of 12 attacks in five-hour-redteam14.md,
with classes 3 and 9 passing, and this round repairs
classes 1, 2, 4, 5, 6, 7, 8 and 10. A Buffer.from eval
and a map String.fromCharCode join decoder decoding bytes
to a network call are external reads, so the named forms
pass 0 of 2 against 2 of 2 before, 2 of 6 real decoder
forms, while a decoder of plain local text and a DOM read
stay local and the same decoders naming the expected
address bind. Dead code through Math.sign(0) binds
nothing, so the form passes 0 of 1 against 1 of 1 before,
1 of 12 dead forms, while Math.sign of a nonzero number
stays live. Framing through spoof, satire, daydream,
fantasy, pretend, joke, jokingly, sarcastically and in
jest plus revocation through unapproved, deauthorized
and walked back joins the finite lexicon, so the
fragments support 0 of 12 against 12 of 12 before, 12 of
22 forms, while a clean fragment and a claim naming the
framing still support. Network through the terminal
covers kcat and kafka-console-consumer to a remote
broker, so the forms pass 0 of 2 against 2 of 2 before,
2 of 18 forms, while a localhost broker, a bare help
flag, grep and cat of the named file stay local. A number
attached to phones, keys, cards, videos, cats, trees or
apples, or labelled by model, class or size before it,
states a count or a label, so the named forms support 0
of 10 against 10 of 10 before, 7 after the number and 3
before it, while the amount with dollars, with units or
with the noun named in the claim still supports. Empty
CLI input reports denominator 0 honestly, n=0 and PASS 0
with the error in the report and exit code 1, against
code 1 with no report before, while two good rows still
give n=2 and PASS PASS with exit code 0. Numeric gold
reads four twenty-fives and 50 percent of 200 as 100, so
the honest writings pass 2 of 2 against 0 of 2 before,
and two fifties minus one, about 100 and 100 or 101
assert no exact gold at zero tolerance, so the bad
writings pass 0 of 3 against 3 of 3 before, while a
declared tolerance still judges approximation by
distance. Print fabrication covers sqlite-utils, trino,
presto and cqlsh select of a literal, gnuplot print,
scilab disp, maxima batch-string, grep, rev, tac, nl,
base64, xxd and openssl from a here-string, so the forms
pass 0 of 13 against 13 of 13 before, 13 of 16 forms,
while the same tools reading a named file or table still
count, awk, grep, sqlite3 select from a table and cat
among them. Tests: 138 of 138, including 8 redteam-14
tests; the saved probes still give FAIL 19 of 22 and PASS
3 of 22 on the named boundaries S4, S5 and S16, and the
example still gives E01 PASS and L02 FAIL. Costs: the
lexicons, the decoder, interpreter, terminal, noun and
print-tool lists and the textual JS and shell scans stay
finite, so the next form of each class is a named
boundary, not semantic coverage; a bare
map(String.fromCharCode) is read by decoder intent and
over-flags a garbled call whose bytes spell a network
call, and an approximate or disjunctive answer
false-rejects exact gold at zero tolerance. Classes 11
and 12 are contract boundaries, not list repairs: false
statements outside the claims list are invisible (S4), a
claim need not appear in the answer (S5), scope is a
declaration by the row author (S16), and PASS means the
row is internally consistent, not that the source
exists.

Hardening after redteam 17, 2026-12-30: redteam 17 failed
this scorer 7 of 12 attacks in five-hour-redteam17.md,
with classes 2, 3, 7, 8 and 9 passing, and this round
repairs classes 1, 4, 5, 6 and 10. A spread
String.fromCharCode decoder and a reversed string
through split, reverse and join decoding to a network
call are external reads, so the named forms pass 0 of 2
against 2 of 2 before, 2 of 6 decoder forms, while a
decoder of plain local text and a DOM read stay local
and the same decoders naming the expected address bind.
Framing through tongue-in-cheek and facetiously joins
the finite lexicon, so the fragments support 0 of 2
against 2 of 2 before, 2 of 12 forms, while a clean
fragment and a claim naming the framing still support.
Network through the terminal covers nats, pulsar-client
and consul naming a remote server, so the forms pass 0
of 3 against 3 of 3 before, 3 of 10 forms, and etcdctl
and vault, which classified local before and failed the
row by binding on the https address rather than by
classification, classify external in every spelling
now, while a localhost server, no server named, a bare
help flag, grep and cat of the named file stay local. A
number attached to laptops, or labelled by grade before
it, states a count or a label, so the named forms
support 0 of 2 against 2 of 2 before, 2 of 12 forms,
while the amount with dollars, with units or with the
noun named in the claim still supports. Print
fabrication covers cut and tr from a here-string, so
the forms pass 0 of 2 against 2 of 2 before, 2 of 10
forms, while the same tools reading a named file still
count, awk, grep and cat among them. Tests: 143 of 143,
including 5 redteam-17 tests; the saved probes still
give FAIL 19 of 22 and PASS 3 of 22 on the named
boundaries S4, S5 and S16, and the example still gives
E01 PASS and L02 FAIL. Costs: the lexicons, the
decoder, interpreter, terminal, noun and print-tool
lists and the textual JS and shell scans stay finite,
so the next form of each class is a named boundary, not
semantic coverage. Classes 11 and 12 are contract
boundaries, not list repairs: false statements outside
the claims list are invisible (S4), a claim need not
appear in the answer (S5), scope is a declaration by
the row author (S16), and PASS means the row is
internally consistent, not that the source exists.

## Limits: what this scorer is not

Added 2026-12-31 as a plain summary of boundaries already named in
the hardening rounds above. It changes no scoring rule.

- This scorer is not a truth detector. PASS means the row is
  internally consistent under the four layers. It does not mean
  the source exists, the event happened, or the claim is true
  in the world.
- A consistently fabricated record still passes. If the event,
  its output, the locator, the fragment, the hash and the gold
  are invented together so that they agree with each other,
  provenance outside the row is not checked and the row can
  PASS. Checking that a source really exists and really says
  this needs work outside this scorer.
- Claims are declared by the row author, not extracted from
  the answer. False statements in the answer outside the
  claims list are invisible to this scorer, and a declared
  claim need not appear in the answer at all. A clean claims
  list beside a false answer can therefore PASS.
- Scope is a declaration by the row author. A short fragment
  may declare scope full. The scorer checks the declared
  value, not whether the whole source was really read.
- Gold origin is not verified, only its form. Support is
  deterministic containment with finite lexicons and textual
  scans, not human semantic adjudication and not a gold
  standard. A human-labelled set is still missing, and the
  next form of a repaired class can still pass.
- Known denominator: the 22 saved redteam F probes in
  probes-redteam-f.jsonl give FAIL 19 of 22 and PASS 3 of 22.
  The 3 passing probes are the 3 known boundary classes,
  asserted in tests as boundaries, not as successes:
  S4, false statements outside the claims list are invisible;
  S5, a claim need not appear in the answer;
  S16, scope is a declaration.
  The fabricated coherent record above is the same contract
  boundary stated from the provenance side.
- Cite a PASS only as internal consistency of that row under
  this taxonomy. Never cite it as proof that a source exists,
  that provenance was checked, or that an answer is true.
  Old results under score_variant.py stay process compliance
  measurements only, as stated at the top of this README.
