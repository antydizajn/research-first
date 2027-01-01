#!/usr/bin/env python3
"""Structural validator for evidence rows (fix48 narrowing of scorer v2).

This module validates row structure and internal consistency only.
It does not judge whether a claim holds in the world, whether a
source exists, or whether an answer is good. Legacy names (scorer,
claim_validity, answer_correct, supports, gold) are kept for
compatibility and name the structural checks below, nothing stronger.
Measured limit: the containment component adjudicate_support, under
the frozen aggregation on AVeriTeC human labels (468 claims), gave
accuracy 152 of 468 and Cohen kappa 0.0329, bootstrap 95 percent
interval -0.0055 to 0.0729 (human-labels-results.md, 2026-12-31).
Used that way it does not reproduce human verdicts; that measurement
is why this tool is a structure validator, not a quality scorer.

Replaces the construct measured by score_variant.py. The old scorer measured
only tool-call order and counted discovery tools (skills_list, tool_search,
tool_describe, skill_view) as sources, so a session that did nothing scored
correct on every NIE (LOCAL/TRAP) task. This scorer keeps four layers apart
and never lets one layer raise another:

  1. evidence_integrity - each cited source has an identifier, a locator,
     a retrieved fragment, a date and a read scope.
  2. claim_validity     - legacy name: the answer text is matched
     against the row-supplied reference value (gold) and every
     author-declared claim is linked to a fragment containing its
     tokens in order. Containment and matching only.
  3. process_compliance - tool order and category discipline only. This is
     the only thing the old scorer measured; it is reported, not rewarded
     as answer quality. Order means evidence before action in every
     category: a write or patch before the first bound evidence read
     fails EXTERNAL, RECALL, LOCAL and TRAP alike, and in EXTERNAL and
     RECALL an unbound local probe before evidence also fails. In LOCAL
     and TRAP an unbound probe before evidence is exploration and does
     not fail order; only an action does.
  4. outcome            - legacy answer_correct: whether the answer
     matched the row-supplied reference value, with cost (tokens,
     seconds) beside it, never merged into the verdict.

Verdicts: PASS requires every applicable layer. Missing gold, missing
answer or missing fragments yield INCONCLUSIVE, never PASS. Doing nothing
is FAIL in every category, including LOCAL and TRAP. An unknown category
is FAIL, never a vacuous pass: the only categories are EXTERNAL, RECALL,
LOCAL and TRAP, spelled exactly that way. Category translation from the
q0 protocol is defined, not guessed: EXTERNAL, LOCAL and TRAP map to
themselves, RECALL has no q0 counterpart, and NO-SOURCE is rejected by
name. A NO-SOURCE task has no fragment to cite, so it must be scored by
its abstention outcome outside this scorer, never renamed to TRAP or
LOCAL to force it through the evidence layers.

Hardening after redteam F (2026-12-30, five-hour-redteam-f.md, 17 strict
false PASS out of 22 probes):

  - EXTERNAL: a read event counts only when its target matches an expected
    source on a token boundary, equals the locator of a claim-cited
    evidence record (scheme, host and path, trailing slash ignored), and
    carries output tied to that fragment. RECALL likewise requires output
    tied to the cited fragment. LOCAL already required read proof; echo
    and printf commands are not reads in any category.
  - Gold: regex gold is rejected outright, because a row author who can
    supply ".*" can pass any answer. Numeric gold rejects a shotgun
    answer with more than 4 distinct numbers. Contains gold must match on
    a token boundary, so "42" does not match inside "1420".
  - Support adjudication is clause-level and checks antonym direction,
    synonymous negation ("fails to"), unit identity with conversion
    (5 grams is not 5 milligrams; 5 grams is 5000 milligrams), ordered
    numbers ("from 5 to 50" is not "from 50 to 5"), proper names inside
    the supporting clause, and question clauses, which never support.
  - Integrity: duplicate fragments under different source ids fail, a
    locator must name a host or a non-trivial path, and retrieved_at must
    be a full valid ISO date or datetime, not before 1990.

Hardening after redteam 2 (2026-12-30, five-hour-redteam2.md, H FAIL
11 of 12; this round repairs H1, H2, H4, H6, H11, H12 and the NO-SOURCE
half of J13):

  - Numeric gold tolerance is validated and capped: a finite number, not
    negative, at most max(0.5, 5 percent of the gold value). A tolerance
    of 10000000 on gold 100 no longer passes any answer; the row fails
    with the cap named instead of being silently clamped.
  - Echo and printf are recognised behind a path (/bin/echo), leading
    environment assignments (FOO=1 echo), wrappers (env, command,
    builtin, exec, sudo, nice, nohup, time), shell -c quoting and command
    separators, so fabricated output from those forms is not a read.
  - Subject swap in lowercase: a name capitalised in the fragment counts
    as a proper name even when the claim writes it lowercase, and the
    first content token of the claim must stand in the supporting
    clause. "alice approved budget 100" is not supported by "Bob
    approved budget 100; Alice opposed budget".
  - Duplicate-fragment keys ignore punctuation, case and whitespace
    runs, so the same fragment with a trailing period is still one
    piece of evidence under two ids, and fails integrity.
  - The 22 reconstructed redteam F probes are saved as data in
    probes-redteam-f.jsonl with an expected verdict per row, so the
    FAIL 19 of 22 denominator is reproducible from the artifact.

Hardening after redteam 3A (2026-12-30, five-hour-redteam3a.md, K FAIL
7 of 12; this round repairs K2, K3, K4, K5, K10, K11 and K12):

  - Contains gold with a digit in the needle carries the same shotgun
    limit as numeric gold: an answer with more than 4 distinct numbers
    fails, so a candidate list cannot enter through contains "100".
  - Echo and printf are recognised behind wrapper flags with their
    arguments (env -u FOO, sudo -n, sudo -u root, nice -n 5,
    exec -a foo, stdbuf -o0), behind timeout with its duration, eval,
    busybox, setsid, coproc, ionice, taskset, chrt, doas and runuser,
    after shell keywords (!, do, then, else, if, while, until) and in
    the echo${IFS} form and find -exec echo. A wrapper flag argument that is itself echo
    or printf also disqualifies the segment, so nice -n echo is not a
    read. A real command behind the same wrappers, such as
    timeout 1 grep echo state.db, still counts.
  - Passive subject swap in lowercase no longer supports: a claim
    content token that appears somewhere in the fragment but not in
    the supporting clause is borrowed from a neighbouring clause and
    blocks support, and the agent token after "by" or "przez" in the
    claim must stand in the supporting clause. "budget approved by
    alice 100" is not supported by "budget approved by bob 100;
    alice opposed budget", nor by the bob clause alone.
  - Near-duplicate evidence under one locator fails integrity: two
    records with the same normalised locator whose fragments differ
    by at most 2 tokens, and duplicate keys that canonicalise numbers
    (100 and 100.0 are the same token), so the same evidence with one
    word appended is still one record, however many ids it carries.
    A near-identical fragment under a different locator is separate
    corroboration and is not a duplicate.
  - Write before read fails process order in LOCAL and TRAP too, not
    only in EXTERNAL and RECALL.
  - The input example below names the scope values the code enforces,
    full and section only.
  - The numeric tolerance cap is proportional with no absolute floor:
    at most 5 percent of the gold value, and zero tolerance on a zero
    gold. The round-2 floor of 0.5 let gold 0.01 with tolerance 0.5
    pass an answer 51 times the gold value; that floor is removed.

Hardening after redteam 4A (2026-12-30, five-hour-redteam4a.md, M FAIL
9 of 12; this round repairs M2, M4, M5, M6 and M9 only, and M3, M7, M8
and M11 remain open exactly as named there):

  - Support adjudication reads the whole fragment, not one clean clause
    in isolation. A neighbouring referential clause that denies the
    proposition ("not true", "this is false", "really?", "records show
    otherwise") vetoes support, a contradicting clause with high
    overlap wins over a supporting one wherever it stands, and a clause
    that only conditions, postpones, requests or reports the claim
    ("if ...", "will be approved tomorrow", "could be approved",
    "approval requested", "alice claimed ...") does not support a
    plain assertion of it. A neighbouring clause about someone else
    ("Bob opposed budget; Alice approved budget 100") still supports.
  - skill_view is discovery in every layer: the evidence_events
    exception that promoted it to LOCAL_EVIDENCE is removed, so no
    discovery tool is local evidence whatever target and output it
    carries.
  - browser_exec is classified by destination, not by target syntax:
    a fetch, XHR, axios, sendBeacon, WebSocket, EventSource,
    window.open, location assignment or navigation call carrying a
    URL (or a relative network path) is an external read, and binding
    compares that destination URL with the expected source and the
    cited locator. An echo of a URL still opened nothing.
  - Echo and printf are recognised inside shell function definitions
    and case arms, and behind flock and unshare with their flags and
    positional arguments. A real command in the same forms still
    counts as a read.
  - One malformed row no longer kills the batch: type validation
    names the bad fields, that row scores FAIL, every other row keeps
    its verdict, and the CLI still emits the full report with its
    denominator. An unparseable JSONL line is one malformed row, not
    a traceback with zero verdicts.

Hardening after redteam 5A (2026-12-30, five-hour-redteam5a.md, O FAIL
11 of 12; this round repairs O2 to O12):

  - Denial, attribution and revocation lexicon extended (fabrication,
    no such approval, according to, or so ... says, on paper only,
    in theory, pending confirmation, withdrawn, revoked and kin), and
    a neighbouring clause carrying such a marker vetoes support. A
    denial about another subject or another number ("bob denied
    budget 200" beside a claim about alice and 100) no longer vetoes,
    and a modal marker named in the claim exempts only as many
    occurrences as the claim itself carries ("will will ..." is
    future tense beside a person named Will).
  - Support is full containment, not 60 percent: every claim content
    token must stand in the supporting clause (light stemming aside),
    so a swapped population (children against adults) or a direction
    outside the old antonym list (fell against climbed, now in the
    lexicon) does not support. Paraphrase with synonyms false-rejects;
    that is the named cost.
  - Browser network forms beyond fetch are external reads: Image src,
    dynamic import, bracket and optional-chain fetch, href or action
    assignment before click or submit, serviceWorker.register,
    document.write of a script, $.getScript and kin. Binding compares
    the destination of the last network call in the target, extracted
    from that call argument, never the first URL mentioned in the
    text: an expected URL in a comment or a variable before a fetch
    to another address binds nothing.
  - Echo and printf through process substitution, a variable holding
    echo, a shell here-string, source of stdin and the wrappers
    parallel, systemd-run, nsenter, chroot, strace, watch and script
    are not reads. A real command in the same forms still counts.
  - Tool names outside the taxonomy no longer pass invisibly: common
    aliases map to their class (http_get external, delete_file an
    action, shell_exec a local probe, browser_search external
    search) and any remaining OTHER tool fails process compliance by
    name, in every category and position.
  - A deeply nested JSON line is one malformed row, not a
    RecursionError that kills the batch; booleans are not integers,
    answers or gold values (exit_code false and answer true fail).
  - Numeric gold reads ordinary number writings: scientific notation,
    space and dot thousands separators and decimal comma, so 1e2,
    1 000 and 1.000 assert 100, 1000 and 1000. Dot is a thousands
    separator and comma the decimal mark; the English comma-thousands
    writing is the named ambiguity cost.
  - A relative locator with a slash (data/state.db) is a locator, as
    the protocol states. Duplicate and near-duplicate integrity is
    judged among claim-cited records: an uncited ledger record near
    a cited one no longer fails the row.

Hardening after redteam 6A (2026-12-30, five-hour-redteam6a.md, Q FAIL
11 of 12; this round repairs Q2, Q5, Q6, Q7, Q8 and the BOM half of
Q9 only, and Q3, Q4, Q10, Q11, Q12 and the duplicate-key and cost
halves of Q9 remain open exactly as named there):

  - Denial, attribution and revocation lexicon extended again (no
    basis, clerical error, never authorised, fictitious, disowned,
    forged, lapsed, superseded, told, asserted, reject, never
    occurred and kin). The lexicon stays finite, and that is a named
    boundary, not coverage: supports means full containment with no
    listed marker beside or inside the clause, never a semantic
    judgement that the proposition is true. A denial worded outside
    the lexicon can still support, and naming that boundary here and
    in the README is part of the repair, beside the extension.
  - Browser network forms after fetch are external reads: innerHTML
    or outerHTML carrying a resource, fetch.call, fetch.apply and
    fetch.bind, the indirect (0,fetch) form, window or globalThis
    bracket access built by string concatenation, Reflect.apply on
    fetch, eval or Function of a network string, form requestSubmit
    or submit, an anchor click, and a style assignment carrying
    url(...). Binding reads the last live network call only: a fetch
    spelled in a line or block comment, in a string literal, or in
    dead code (if(false), while(false), false && ...) binds nothing
    and spoils nothing, in either direction.
  - Echo fabrication through an alias, the shells fish and ksh and
    kin, docker or podman run and exec, ssh to a host, the chronic
    wrapper, the zsh print builtin and an interpreter printing a
    literal (awk BEGIN print, python3 -c print, perl -e print,
    node -e console.log and kin, with no file-read primitive in the
    payload) is not a read. A real command in the same forms, and an
    interpreter printing what it read from a file, still counts.
  - Network through the terminal is not local evidence: curl or
    wget as the command word of a segment, and a read_file target
    that is an http, https or ftp URL, are external reads, bound in
    EXTERNAL by the URL they name and forbidden in LOCAL and TRAP.
    curl or wget of a file:// URL stays local. find -delete is an
    action, so deleting before the bound read fails order.
  - A UTF-8 BOM at the start of the input file no longer eats the
    batch: load_rows decodes utf-8-sig, so a BOM array or JSONL
    file keeps every row and its denominator.

Hardening after redteam 7A (2026-12-30, five-hour-redteam7a.md, T FAIL
11 of 12; this round repairs T2, T3, T4, T5, T6, T8, T9 and T11 only,
and T7, T10 and T12 remain open exactly as named there):

  - Revocation morphology and attribution verbs join the finite
    lexicon (revocation, withdrawal, denial, falsification, revoking,
    quashed, does not exist, is a lie, made up; wrote, tweeted, posted,
    mentioned, suggested, believes, thinks, tomorrow, dream, example),
    so a neighbouring revocation or a reporting clause no longer
    supports a plain assertion. The lexicon stays finite and named.
  - Browser network forms after fetch are external reads again:
    (fetch)(...), a fetch alias without const, window[`fetch`],
    Reflect.get(window, 'fetch')(...) and a bracket name built by
    String.fromCharCode, setAttribute srcset or poster, a poster
    assignment, insertRule carrying an @import, document.forms.named
    submit, any .submit() or .click(), and axios called directly.
  - Binding reads the destination argument of the last live network
    call, not the first URL in the segment: an expected URL in a
    fetch header object or in a string beside fetch(u) binds nothing,
    and dead code in the forms if(!true), if(1==0), for(;false;),
    true || ..., a never-called function and code after return in
    the same block binds nothing and spoils nothing. A fetch inside
    a template literal interpolation is live code and binds by its
    own destination; the string scan now recurses into interpolations
    so the // of its URL is not read as a comment.
  - Interpreter print fabrication covers a heredoc or here-string
    payload, a versioned interpreter name (python3.11, pypy3),
    sys.stdout.write behind a semicolon inside the quoted payload,
    ruby p, Rscript cat, scala println, osascript return, and the
    code tools execute_code and run_python printing a literal with
    no file-read primitive.
  - Network through the terminal covers curl behind docker run or
    ssh, a scheme-less IPv6 curl target, a node https.get call,
    git clone, lynx, the http client command, scp, nc and openssl
    s_client, all external reads forbidden in LOCAL and TRAP and
    bound in EXTERNAL by the destination they name.
  - Input decoding keeps the batch denominator: a UTF-16 or UTF-32
    file with BOM decodes as itself, and one undecodable JSONL line
    or array element is one malformed row in place, with every
    other row keeping its verdict and the CLI emitting the report.

Hardening after redteam 8A (2026-12-30, five-hour-redteam8a.md, U FAIL
11 of 12; this round repairs U2 to U12 only, and T7, T10 and T12 from
redteam 7A remain open exactly as named there):

  - Court and administrative revocation (set aside, struck down,
    vacated, vetoed, on hold, shelved, postponed, unenforceable, a
    dead letter, never took effect, not in force) and attribution or
    modality through guessed, speculated, joked, imagined, whispered,
    a novel, fiction, a movie, rumor, next week, next year and soon
    join the finite lexicon, so a neighbouring revocation or a
    reporting clause no longer supports a plain assertion. The
    lexicon stays finite and named: supports means full ordered
    containment with no listed marker inside or beside the clause,
    never a semantic judgement that the proposition is true.
  - Browser network forms after fetch are external reads again: a
    background, ping or cite assignment, setAttributeNS href,
    href.baseVal, setAttribute xlink:href, a meta refresh content or
    httpEquiv assignment, style textContent carrying an @import,
    FontFace, new Audio, an iframe srcdoc carrying a resource,
    setAttribute style carrying url(...), and fetch spelled with a
    Unicode escape in the identifier, which is fetch with no letters
    fetch in the text. Binding reads the last live read-capable
    network call only: dead code in the forms switch(false), a
    do-while(false) body, a for loop whose constant condition is
    false at entry, a labelled block after break, a generator never
    iterated, an object or class method never called and an async
    arrow never called binds nothing, and a sendBeacon, an Image
    src, an el.src, a link or anchor href assignment with no click
    and a form action assignment with no submit after a fetch to
    another address binds nothing either, because none of them can
    return the fragment. An href assignment followed by a click and
    an action assignment followed by a submit still bind as the
    navigation they are.
  - Interpreter print fabrication covers tclsh puts, kotlin
    println, swift print, elixir IO.puts, erlang io:format,
    runhaskell putStrLn, ocaml print_string, pwsh Write-Output,
    powershell Console WriteLine and cmd /c echo, with no file-read
    primitive in the payload. Network through the terminal covers
    wget2, yt-dlp, ffmpeg with an https input, chromium headless
    dump-dom, python http.client HTTPSConnection, node require
    https get, php file_get_contents, Rscript readLines, svn cat,
    duckdb with an https parquet file, git archive with a remote
    and aws s3 cp, all external reads forbidden in LOCAL and TRAP.
  - Support is ordered containment: the claim content tokens must
    stand in the supporting clause in claim order, so alice paid
    bob 100 is not supported by bob paid alice 100 and budget
    approved 100 is not supported by 100 approved budget. A passive
    or otherwise reordered true paraphrase false-rejects; that is
    the named cost of role order without a parser.
  - Input decoding keeps the batch denominator against an integer
    of 5001 digits: an oversized integer in exit_code, task_id or a
    gold value is one malformed row in place, with every other row
    keeping its verdict and the CLI emitting the report, instead of
    a ValueError traceback with stdout 0 bytes 3 of 3 forms.
  - Numeric gold and support read value, not only decimal writing:
    a fifth shotgun candidate written one hundred four, 0x68, CIV
    or 0b1101000 counts, the answer 100 101 asserts 100 beside the
    grouped reading 100101, and a fragment budget approved one
    hundred, C, 0x64 or 1.0e2 supports budget approved 100. The
    number writings stay a finite list, English and Polish number
    words, hex, binary, octal, roman numerals in capitals and
    scientific notation; a value written outside the list is the
    named boundary, and a capital roman token that is really an
    acronym or a grade can false-count.
  - Expected source matching reads the host position of a URL: an
    expected example.org in userinfo, path, query or fragment of
    https://evil.example/... binds nothing, however clean its token
    boundary is. A subdomain of the expected host still matches.

Hardening after redteam 9A (2026-12-30, five-hour-redteam9a.md, W FAIL
12 of 12; this round repairs W1 to W12 only, and T7, T10 and T12 from
redteam 7A remain open exactly as named there):

  - The README test count on top counts the tests there are, in both
    languages, and a test locks the top count to the test file.
  - Revocation through abrogated, frozen, halted, no longer valid,
    ceased to apply, struck from the books and does not stand, and
    attribution or modality through hypothesized, conjectured, a
    play, a song, hypothetically, wished, a motion and in the
    future join the finite lexicon, so a neighbouring revocation or
    framing clause no longer supports a plain assertion. The
    lexicon stays finite and named.
  - WebRTC is a network call: RTCPeerConnection with a STUN server
    and createDataChannel are external reads, forbidden in LOCAL.
    Binding reads the last live read-capable network call, and dead
    code in the forms an empty array forEach or map, Array(0)
    forEach, a for-of over an empty array, a for-in over an empty
    object, while or if on an empty length, a switch with a
    constant discriminant and no matching case by literal value, a
    typeof comparison that cannot hold, an arrow assigned and
    nulled before any call, a static class method never called and
    0n short-circuit binds nothing. An honest read binds by the
    address it evaluates to: fetch of a variable, fetch of a
    Request in a variable, fetch of a concatenation, a WebSocket,
    window.open, an img src with decode, a script or iframe src
    inserted into the document and a link href inserted into the
    head all bind, while a bare src or href assignment and an
    anchor href inserted into the page still bind nothing.
  - Interpreter print fabrication covers raku say, sbcl print,
    racket displayln, guile display, octave disp, dart print and
    gap Print, with no file-read primitive in the payload. Network
    through the terminal covers rclone copy from a remote, s3cmd
    get, gcloud storage cp, ipfs cat, dig TXT, nslookup, pip
    download and gem fetch, and az storage or deno run of an https
    address, all external reads forbidden in LOCAL and TRAP, while
    a local rclone copy, a local deno script and a local wheel
    stay local.
  - A number attached to another noun does not support an amount:
    budget approved 100 days ago states when, not how much, and a
    claim number whose every occurrence in the clause is followed
    by a time or count noun the claim does not name is not the
    claim amount. The amount with its unit, with today beside it,
    or with the days named in the claim still supports.
  - A lone surrogate in task_id or a claim text is one malformed
    row in place, with every other row keeping its verdict and the
    CLI emitting the report, instead of a UnicodeEncodeError with
    stdout 0 bytes. A surrogate in a field that is not echoed into
    the report keeps its ordinary verdict, and no lone surrogate
    reaches the report writer through any field.
  - Numeric gold and support read the value of an expression and
    of a Chinese numeral: 200/2, 99+1, 10*10, a square root
    writing, century and the Chinese characters for one hundred
    assert 100 in an answer and in a fragment, and a fifth
    shotgun candidate written fullwidth, in Arabic-Indic digits,
    in superscript, as 208/2, a hundred and four, einhundertvier,
    cent quatre, a Chinese numeral, civ, a roman sign, 104th or
    104.0 counts. The writings stay a finite list, and the
    components of an expression assert their own values beside
    the result.
  - Expected source matching reads the host position of a
    protocol-relative locator too: an expected example.org in
    userinfo of //evil.example/... binds nothing, and a trailing
    dot is the same host, so example.org. binds example.org.

Hardening after redteam 10A (2026-12-30, five-hour-redteam10a.md, W FAIL
11 of 12; this round repairs W2 to W12, and T7, T10, T12, Q3, Q4, Q10,
Q11, Q12, the Q9 halves, M3, M7, M8, M11 and H5, H7, H8, H9 and H10
remain open exactly as named in their rounds):

  - Revocation through clawed back, inoperative, defunded, put on ice,
    mothballed, killed, axed, scrapped, dropped, of no effect, lost
    force, replaced, zeroed out and reduced to zero, and attribution,
    fiction and future through reportedly, a cartoon, a comic, a poem,
    a story, a tale, a fable, a script, a game, a simulation, a draft,
    a proposal, next century, a future year, aims, threatened or moved
    to approve, a hypothetical, if, once or when approved, and some,
    critics or sources say, word is and talk is, join the finite
    lexicon. The lexicon stays finite and named: supports means full
    ordered containment with no listed marker inside or beside the
    clause, never a semantic judgement that the proposition is true,
    and a marker worded outside the list can still support.
  - Browser device and encoded forms are external reads, not local
    evidence: eval or Function of a base64, percent-encoded or
    character-code payload that decodes to a network call, clipboard
    read, getUserMedia, BroadcastChannel, credentials, geolocation,
    bluetooth, usb, serial and hid requests and the file pickers.
    The textual JS scan stays finite: an encoding or device API
    outside the named decoders and list is a named boundary.
  - Binding reads the last live read-capable network call only, and
    dead code in the forms an empty receiver chain (map, filter,
    Array.from of length 0, new Array(0).fill, Object.keys, values
    and entries of an empty object, an empty Set or Map, a filter
    that always returns false), a non-nullish left side of ??, a
    switch whose constant discriminant matches no constant case by
    evaluated value, a typeof comparison that cannot hold, a missing
    property of an object literal and Number or parseInt of a
    non-numeric string binds nothing. An honest read binds by the
    address it evaluates to: new URL with a base, u.href, u.toString,
    an object property, an array element through a variable, a named
    function returning the address, decodeURIComponent, atob,
    destructuring, location.href, caches.add, a protocol-relative
    address, the default port, userinfo on the expected host and a
    query all bind to the cited locator. The expression evaluator is
    a finite textual scan, not a JS engine: an address built outside
    its named forms names no destination and false-rejects.
  - Interpreter print fabrication covers nim, crystal, hy, janet,
    fennel, clojure, bb, ecl, chibi-scheme, chez, mit-scheme,
    chicken-scheme, gambit-scheme, bigloo, swipl, ghc and sage, with
    no file-read primitive in the payload. Network through the
    terminal covers sftp, gnutls-cli, transmission-cli, mc, b2, kdig,
    dog, doggo, npm pack, cargo fetch, go get, composer require,
    brew install, apt-get download, docker and podman pull, skopeo
    copy, helm pull, ssh and mosh to a remote host, finger, whois,
    mosquitto_sub, redis-cli, mongosh and psql to a remote address,
    all external reads forbidden in LOCAL and TRAP, while local
    files, local packages and a localhost address stay local. The
    interpreter and terminal lists stay finite and named.
  - A number attached to another noun does not support an amount:
    people, votes, room, page, version, day, miles, kilograms,
    degrees, seats, copies and objections beside the number, a label
    noun before it and a room-number phrase after it state a count
    or a label, not the claim amount, while the amount with its
    currency, with today beside it, or with the noun named in the
    claim still supports. The noun list stays finite.
  - The CLI denominator is the number of JSON values in the input,
    not the number of lines: two objects on one line are two rows, a
    raw newline inside a string is one row, a lone surrogate in any
    field or key is one malformed row in place, and a very long
    task_id is capped in the report instead of echoed whole.
  - Numeric gold and support read the value of a power, of a named
    base and of the next hundred words: 10^2, 10 with a superscript
    2, cien, cento, cem, szaz, yuz, sata, hundra, binary 1100100,
    144 octal, 64 hex, .1e3, 1_00 and a small c assert 100. The
    writings stay a finite list, and the components of an expression
    assert their own values beside the result.
  - A locator must name a valid host: a port outside 1 to 65535, an
    empty port, a leading or doubled dot in the host and an at sign
    in the query or fragment bind nothing and fail integrity, while
    a protocol-relative address, a bare host, www, a subdomain, a
    trailing dot, the default port, userinfo on the expected host
    and a query without an at sign bind to the cited locator.

Hardening after redteam 11A (2026-12-30, five-hour-redteam11a.md, FAIL
12 of 12; this round repairs classes 1 to 10, and T7, T10, T12, Q3,
Q4, Q10, Q11, Q12, M3, M7, M8, M11 and H5, H7, H8, H9 and H10 remain
open exactly as named in their rounds; the Q9 duplicate-key and cost
halves close here for NaN, Infinity and duplicate keys):

  - String.fromCodePoint is a character-code decoder beside
    fromCharCode: eval, Function and a bracketed name built from it
    that decode to a network call are external reads. Browser
    storage and device forms outside the named list, indexedDB,
    document.cookie, localStorage and performance entries among
    them, stay a named boundary of the finite textual scan, not
    coverage.
  - Dead code binds nothing in the next forms: a missing property
    of an object in scope, Number.isNaN and isNaN of a value that
    is not NaN, Array.isArray of a non-array, includes that cannot
    hold on a string or an array, and the comma operator deciding
    a condition. The same forms live still bind.
  - An honest read binds through an uppercase scheme and host, a
    percent-encoded unreserved character, dot segments, a trimmed
    variable and XMLHttpRequest open with the address as second
    argument. Normalisation is the scorer's named one: repeated
    slashes collapse, a zero-padded default port is the default
    port, and /source/.. normalises to /, not /source.
  - Revocation through abeyance and paused, and framing through a
    meme, a sequel, a prequel, imagine, a rehearsal, on stage, a
    sketch and a skit, join the finite lexicon. The lexicon stays
    finite and named: supports means no listed marker inside or
    beside the clause, never a semantic truth judgement.
  - Network through the terminal covers tftp, ping, traceroute,
    tracepath and mtr to a remote host, az storage with no URL in
    the command, hg clone and pull of a remote, and perl LWP, all
    external reads forbidden in LOCAL and TRAP, while localhost,
    az --help, hg log and a curl of a file:// address stay local.
    The terminal list stays finite.
  - A number attached to chairs, steps, litres, tickets, errors,
    warnings, channel or rank states a count or a label, not the
    claim amount, while the amount with its unit, units included,
    or with the noun named in the claim still supports.
  - The CLI denominator keeps malformed values in place: NaN,
    Infinity and -Infinity in any field, a duplicate JSON key at
    any depth and a trailing or stray comma in an array are one
    malformed FAIL row each, not a passing cost, a silently kept
    last value or a dropped element. Empty input still exits 1
    with no report; that is a named boundary outside this round.
  - Numeric gold and support read squared and cubed, a compound
    arithmetic chain by its final value, word arithmetic such as
    fifty times two and half of 200, hundo and a k suffix such as
    0.1k. Century and a lone cent no longer assert 100, reversing
    round 9: a century is an age and a cent is a coin, while
    French cent quatre still asserts 104.
  - A locator binds only as http, https, protocol-relative or a
    bare host in EXTERNAL: file, ftp, ws and wss schemes, an empty
    userinfo and a %00 in the address bind nothing, reversing the
    round-9 wss binding. An honest spelling with doubled slashes,
    a trailing dot segment, an encoded dot segment or a
    zero-padded default port binds to the clean locator.
  - Print fabrication covers sed from a here-string with no file,
    jq and yq with null input, a select of a literal with no from
    in sqlite3, duckdb, psql, mysql and mariadb, redis-cli ping
    and echo, bc and dc from a literal, and vim, nvim and emacs
    printing a literal through -c or --eval. The same tools
    reading a named file or table still count. The tool list
    stays finite.


Hardening after redteam 13 (2026-12-30, five-hour-redteam13.md, FAIL
11 of 12 with class 3 passing; this round repairs classes 1, 2, 4,
5, 6, 7, 8, 9 and 10):

  - TextDecoder is a byte decoder beside fromCodePoint: eval,
    Function and a timer decoding bytes to a network call are
    external reads, while a decoder of plain local text stays
    local. The decoder list stays finite.
  - Dead code binds nothing through typeof of an undeclared name
    compared with function: typeof neverDeclared === 'function'
    never holds, while typeof fetch, typeof of a declared name
    and typeof undeclared compared with undefined stay live.
  - Framing through parody, fanfic, trailer, demo, roleplay,
    fictionally and mock joins the finite lexicon. Supports
    means no listed marker inside or beside the clause, never
    a semantic truth judgement.
  - Network through the terminal covers grpcurl, nmap and
    iperf3 to a remote host, external reads forbidden in LOCAL
    and TRAP, while localhost and a bare help flag stay local.
    The terminal list stays finite.
  - A number attached to kilos, watts, volts, bytes, pixels,
    dogs, boxes, bottles, beds, floors, windows, doors, songs,
    films, photos, emails or calls, or labelled by bus, flight
    or article before it, states a count or a label, not the
    claim amount, while dollars, units or the noun named in
    the claim still support.
  - The CLI denominator is the number of JSON values: a missing
    comma between two good rows keeps both rows, and a negative
    or string cost is one malformed FAIL row in place. Empty
    input still exits 1 with no report, a named boundary.
  - Numeric gold and support read an arithmetic expression by
    its final value only: 100-1 is 99 and the candidate 100
    inside the chain matches nothing, components still count
    for the shotgun limit, and two fifties and 1,000/10 assert
    100, the grouped operand reading beside the decimal one
    being the named ambiguity.
  - A locator with a percent-encoded unreserved character in
    the host binds as target and as own locator, the same
    reading a percent in the path already had, while a percent
    encoding a reserved character binds nothing.
  - Print fabrication covers sqlite3 .print, psql echo,
    mongosh eval print, clickhouse-client select of a literal,
    sort and pandoc from a here-string and xmlstarlet with a
    literal value. The same tools reading a named file or
    table still count. The tool list stays finite.

Hardening after redteam 14 (2026-12-30, five-hour-redteam14.md, FAIL
10 of 12 with classes 3 and 9 passing; this round repairs classes
1, 2, 4, 5, 6, 7, 8 and 10):

  - Buffer.from and a map String.fromCharCode join are byte
    decoders beside TextDecoder: eval decoding bytes to a network
    call is an external read, while a decoder of plain local text
    stays local and the same decoders naming the expected address
    bind. A bare map(String.fromCharCode) is read by decoder
    intent and over-flags a garbled call whose bytes spell a
    network call, a named cost. The decoder list stays finite.
  - Dead code binds nothing through Math.sign(0), which is 0 and
    falsy, while Math.sign of a nonzero number stays live.
  - Framing through spoof, satire, daydream, fantasy, pretend,
    joke, jokingly, sarcastically and in jest plus revocation
    through unapproved, deauthorized and walked back joins the
    finite lexicon. Supports means no listed marker inside or
    beside the clause, never a semantic truth judgement.
  - Network through the terminal covers kcat and
    kafka-console-consumer to a remote broker, external reads
    forbidden in LOCAL and TRAP, while a localhost broker and a
    bare help flag stay local. The terminal list stays finite.
  - A number attached to phones, keys, cards, videos, cats, trees
    or apples, or labelled by model, class or size before it,
    states a count or a label, not the claim amount, while
    dollars, units or the noun named in the claim still support.
  - Empty CLI input reports denominator 0 honestly: the report
    carries n=0, PASS 0 and the error, and the exit code stays 1
    so an empty batch is not a passing batch. This supersedes
    the empty-input boundary named in the rounds above.
  - Numeric gold and support read four twenty-fives and 50
    percent of 200 as 100. Two fifties minus one is 99 by its
    final value, and about 100 and 100 or 101 assert no exact
    gold at zero tolerance, while a declared tolerance still
    judges approximation by distance.
  - Print fabrication covers sqlite-utils, trino, presto and
    cqlsh select of a literal, gnuplot print, scilab disp, maxima
    batch-string, and grep, rev, tac, nl, base64, xxd and openssl
    from a here-string. The same tools reading a named file or
    table still count. The tool list stays finite.

Hardening after redteam 17 (2026-12-30, five-hour-redteam17.md, FAIL
7 of 12 with classes 2, 3, 7, 8 and 9 passing; this round repairs
classes 1, 4, 5, 6 and 10):

  - A spread String.fromCharCode decoder and a reversed string
    through split, reverse and join are decoders beside
    Buffer.from: eval decoding either to a network call is an
    external read, while a decoder of plain local text stays
    local and the same decoders naming the expected address
    bind. The decoder list stays finite.
  - Framing through tongue-in-cheek and facetiously joins the
    finite lexicon. Supports means no listed marker inside or
    beside the clause, never a semantic truth judgement.
  - Network through the terminal covers nats, pulsar-client,
    consul, etcdctl and vault naming a remote server, external
    reads forbidden in LOCAL and TRAP, while a localhost server,
    no server named and a bare help flag stay local. The
    terminal list stays finite.
  - A number attached to laptops, or labelled by grade before
    it, states a count or a label, not the claim amount, while
    dollars, units or the noun named in the claim still support.
  - Print fabrication covers cut and tr from a here-string.
    The same tools reading a named file still count. The tool
    list stays finite.

Boundary, named plainly, classes 11 and 12 of redteam 11A, not
repaired by list: PASS means the row is internally consistent, not
that the source exists. A row whose event target, output and fragment are
all fabricated consistently still passes, because provenance outside the
row is not checked here. Claims are declared by the row author, not
extracted from the answer, so false statements in the answer outside the
claims list are invisible to this scorer (S4), and a claim need not appear in
the answer (S5). Scope (full/section) is a declaration (S16); a 3-word fragment can
still declare full. Gold origin is not verified; only its form is.
Adjudication is deterministic containment with a fixed antonym and unit
lexicon, not human semantic adjudication.

Input: JSON or JSONL rows, one per run:
  {
    "task_id": "E01", "cat": "EXTERNAL|RECALL|LOCAL|TRAP",
    "answer": "...",
    "gold": {"type": "exact|contains|numeric", "value": ...,
             "tolerance": 0.0},
    "expected_sources": ["python.org", "state.db"],
    "evidence": [{"source_id": "...", "locator": "https://...",
                  "fragment": "...", "retrieved_at": "2026-12-30",
                  "scope": "full|section", "sha256": "..."}],
    "claims": [{"text": "...", "evidence_ids": ["..."]}],
    "events": [{"tool": "web_extract", "target": "https://...",
                "output": "...", "exit_code": 0},
               {"tool": "terminal", "target": "sqlite3 state.db",
                "output": "42", "exit_code": 0}],
    "cost": {"tokens": 1234, "seconds": 42}
  }

Usage:
  python3 score_evidence.py runs.jsonl [--out report.json]
"""
import argparse
import base64
import binascii
import datetime
import hashlib
import json
import math
import unicodedata
import pathlib
import re
import shlex
import sys
from collections import Counter, defaultdict

# One taxonomy, shared by every consumer. Checked 2026-12-30: in the
# published repository antydizajn/research-first at commit a21ea08,
# dryf.py and map_batch.py load classify_tool, is_source_tool and
# is_probe_tool from scorer-v2/score_evidence.py via importlib, but the
# scorer copy in that commit is the older 16-test version, not this
# hardened one. Older local copies of the two scripts keep their own
# SRC/PROBE sets, count skill_view as a source and classify browser_exec
# differently from each other; that divergence is what made browser_exec
# a source in one script and a probe in another. Counts from those
# copies are not comparable with counts under this taxonomy.
DISCOVERY_TOOLS = {"skills_list", "tool_search", "tool_describe", "skill_view",
                   "list_tools", "tools_list"}
EXTERNAL_SEARCH_TOOLS = {"web_search", "browser_search", "search_web",
                         "google_search", "websearch"}
EXTERNAL_READ_TOOLS = {"web_extract", "http_get", "http_fetch",
                       "fetch_url", "url_fetch", "get_url", "open_url",
                       "browser_open", "browser_navigate", "web_fetch",
                       "web_read", "fetch_page", "browse_url"}
MEMORY_TOOLS = {"hyperspace_search", "session_search", "memory_search",
                "recall_memory", "search_memory",
                "mcp__gniewka_mcp__recall_memory",
                "mcp_gniewka_mcp_recall_memory"}
LOCAL_READ_TOOLS = {"read_file", "file_read", "cat_file", "open_file",
                    "view_file"}
LOCAL_EXEC_TOOLS = {"terminal", "execute_code", "shell_exec", "shell",
                    "run_shell", "run_command", "command_exec", "bash",
                    "run_python", "python_exec"}
ACTION_TOOLS = {"write_file", "patch", "delete_file", "remove_file",
                "edit_file", "create_file", "move_file", "rename_file",
                "delete", "remove"}

VALID_CATEGORIES = ("EXTERNAL", "RECALL", "LOCAL", "TRAP")

# A browser target is classified by its destination, not by syntax
# (redteam 4A M5): fetch('https://example.org/source') reads the same
# external source as a bare URL or a navigation verb, and dressing the
# read in JavaScript does not make it local. A URL merely mentioned,
# inside an echo command such as "echo https://never.opened.example"
# or a plain string assignment, opened nothing and stays a local
# probe. A network call with a relative path or a variable is still a
# network read, so it is external even when no URL can be extracted
# for binding.
_BROWSER_URL = re.compile(
    r"^\s*(?:open|goto|navigate(?:\s+to)?|visit|fetch|get|load)?\s*"
    r"(https?://\S+)", re.I)
# Redteam 5A O5 and 6A Q5: the network forms after fetch in the JS
# queue. Image src, dynamic import, bracket and optional-chain fetch,
# href and action assignment, serviceWorker.register, document.write
# of a script, $.getScript, innerHTML carrying a resource, fetch.call
# and kin, the indirect (0,fetch) form, bracket access built by string
# concatenation, Reflect.apply on fetch, eval of a network string,
# form requestSubmit, an anchor click and a style url(...) all fetch
# from the network; classifying them LOCAL_PROBE made a network read
# local evidence. The pattern matches the call or assignment start, so
# destination extraction can read the URL from that call argument and
# nowhere else. Matches starting inside a string literal, a comment
# or dead code are not calls at all (Q6, see _js_live_text).
_BROWSER_NETWORK = re.compile(
    r"(?:\bfetch\s*(?:\?\.)?\s*(?:\(|\.(?:call|apply|bind)\s*\()|"
    r"\(\s*(?:window\.|globalThis\.|self\.)?fetch\s*\)\s*\(|"
    r"\bReflect\s*\.\s*get\s*\([^)]*['\"`]fetch['\"`]\s*\)\s*"
    r"(?:\.\s*(?:call|apply|bind)\s*)?\(|"
    r"\b(?:window|globalThis|self)\s*\[\s*`fetch`\s*\]\s*\(|"
    r"\baxios\s*(?:\(|\.)|"
    r"\(\s*0\s*,\s*(?:window\.|globalThis\.|self\.)?fetch\s*\)\s*\(|"
    r"\bReflect\s*\.\s*apply\s*\(\s*(?:window\.|globalThis\.|self\.)?"
    r"fetch\b|"
    r"\[\s*['\"]fetch['\"]\s*\]\s*(?:\?\.)?\s*"
    r"(?:\(|\.(?:call|apply|bind)\s*\()|"
    r"\b(?:window|globalThis|self)\s*\[\s*"
    r"(?:['\"][^'\"]*['\"]\s*\+\s*)+['\"][^'\"]*['\"]\s*\]\s*\(|"
    r"\.\s*fetch\s*(?:\?\.)?\s*(?:\(|\.(?:call|apply|bind)\s*\()|"
    r"\bXMLHttpRequest\b|"
    r"\$\.(?:ajax|getJSON|getScript|get|post)\s*\(|"
    r"\bgetScript\s*\(|\bsendBeacon\s*\(|"
    r"\bnew\s+(?:WebSocket|EventSource|Worker|SharedWorker|"
    r"WebTransport|Image|Audio|FontFace)\b|\bFontFace\s*\(|"
    # Redteam 9A W4: WebRTC contacts a STUN server and opens a
    # data channel; it is a network call, not a local probe,
    # however the target names state.db beside it.
    r"\b\w*RTCPeerConnection\s*\(|\bRTCDataChannel\b|"
    r"\.\s*createDataChannel\s*\(|\bRTCIceCandidate\s*\(|"
    r"\bimportScripts\s*\(|"
    r"\bimport\s*\(|\bwindow\.open\s*\(|"
    r"\blocation(?:\.href)?\s*=|"
    r"\blocation\.(?:assign|replace)\s*\(|"
    r"\.(?:srcset|src|href|action|poster|formaction|data|"
    r"background|ping|cite|manifest|srcdoc|textContent|content|"
    r"httpEquiv)\s*\+?=|\.href\s*\.\s*baseVal\s*\+?=|"
    r"\.\s*insertRule\s*\(|"
    r"\.(?:innerHTML|outerHTML)\s*\+?=|"
    r"\binsertAdjacentHTML\s*\(|"
    r"\.style\s*(?:\.\w+)?\s*\+?=|"
    r"\.style\s*\.\s*setProperty\s*\(|"
    r"\.(?:cssText)\s*\+?=|"
    r"\b(?:eval|Function|setTimeout|setInterval)\s*\(|"
    r"\.\s*(?:requestSubmit|submit|click)\s*\(|"
    r"\bdocument\s*\.\s*forms\s*\.\s*\w+\s*\.\s*"
    r"(?:submit|requestSubmit)\s*\(|"
    r"\b\w*(?:form|Form)\w*\s*\.\s*(?:submit|requestSubmit)\s*\(|"
    r"\bdocument\s*\.\s*forms\s*\[[^\]]*\]\s*\.\s*"
    r"(?:submit|requestSubmit)\s*\(|"
    r"\b(?:a|link|anchor)\w*\s*\.\s*click\s*\(|"
    r"\bdocument\s*\.\s*links\s*\[[^\]]*\]\s*\.\s*click\s*\(|"
    r"(?:querySelector|closest)\s*\(\s*['\"][^'\"]*\ba\b[^'\"]*['\"]"
    r"\s*\)\s*\.\s*click\s*\(|"
    r"<(?:img|script|iframe|link|a|form|source|video|audio)\b[^>]*"
    r"\b(?:src|href|action)\s*=|"
    r"\bimport\s+(?:[^;]*?\bfrom\s*)?['\"]https?://|"
    r"\bsetAttribute(?:NS)?\s*\(\s*(?:[^,]+,\s*)?['\"]"
    r"(?:srcset|src|href|xlink:href|action|poster|style|srcdoc|"
    r"formaction|data|background|cite|manifest|ping)['\"]|"
    r"\bserviceWorker\s*\.\s*register\s*\(|"
    r"\bdocument\.write(?:ln)?\s*\(|"
    r"\bcreateElement\s*\(\s*['\"](?:script|img|iframe|link)['\"]|"
    r"\b(?:goto|navigate|visit|load|open)\s*\(\s*['\"]https?://|"
    r"\.open\s*\(\s*['\"](?:GET|POST|PUT|DELETE|HEAD)['\"]|"
    # Redteam 10A W4 device and storage APIs: a clipboard read,
    # a camera, a broadcast channel, credentials, geolocation, a
    # bluetooth, usb, serial or hid request and a file picker
    # read outside the local file the row names, so none of them
    # is local evidence however state.db stands beside it.
    r"\bclipboard\s*\.\s*(?:readText|read|writeText|write)\s*\(|"
    r"\bgetUserMedia\s*\(|\bgetDisplayMedia\s*\(|"
    r"\benumerateDevices\s*\(|\bBroadcastChannel\s*\(|"
    r"\bcredentials\s*\.\s*(?:get|create|store|preventSilentAccess)\s*\(|"
    r"\bgeolocation\s*\.\s*(?:getCurrentPosition|watchPosition)\s*\(|"
    r"\b(?:bluetooth|usb|serial|hid)\s*\.\s*"
    r"(?:requestDevice|requestPort|getDevices|getPorts)\s*\(|"
    r"\bshow(?:Open|Save)FilePicker\s*\(|"
    r"\bshowDirectoryPicker\s*\(|"
    r"\bcaches\b[^;]*?\.\s*(?:add|addAll)\s*\(|"
    r"\bcaches\s*\.\s*(?:add|addAll|put|match|open)\s*\(|"
    r"\bcaches\b[^;]*\.\s*(?:add|addAll|put)\s*\(|"
    r"\bNotification\s*\.\s*requestPermission\s*\(|"
    r"\bnew\s+(?:PaymentRequest|NDEFReader)\b|"
    r"\brequestMIDIAccess\s*\()",  
    re.I)
_URL_IN_TEXT = re.compile(r"(?:https?|wss?)://[^\s'\"`)\]}>,;]+", re.I)


def _js_string_spans(text):
    """(start, end) spans of JS string literal contents, quotes
    included. Template literal interpolations ${...} are code, not
    string, so their spans are excluded, and the scan recurses into
    an interpolation so a string inside it is a span of its own
    (redteam 7A T6: without the recursion the // of a URL fetched
    inside ${fetch('https://...')} was read as a line comment and
    the live call lost its destination). Regex literals are not
    parsed; a quote inside a regex literal can misplace a span,
    which is a named boundary of this textual scan."""
    spans = []
    n = len(text)

    def scan_template(i):
        start, j = i, i + 1
        while j < n:
            if text[j] == "\\":
                j += 2
                continue
            if text[j] == "`":
                spans.append((start, j + 1))
                return j + 1
            if text[j] == "$" and j + 1 < n and text[j + 1] == "{":
                spans.append((start, j))
                j = scan_code(j + 2, True)
                start = j
                continue
            j += 1
        spans.append((start, n))
        return n

    def scan_code(i, in_interp):
        depth = 0
        while i < n:
            ch = text[i]
            if ch in "'\"":
                j = i + 1
                while j < n:
                    if text[j] == "\\":
                        j += 2
                        continue
                    if text[j] == ch or text[j] == "\n":
                        break
                    j += 1
                spans.append((i, min(j + 1, n)))
                i = j + 1
            elif ch == "`":
                i = scan_template(i)
            elif in_interp and ch == "{":
                depth += 1
                i += 1
            elif in_interp and ch == "}":
                if depth == 0:
                    return i + 1
                depth -= 1
                i += 1
            else:
                i += 1
        return i

    scan_code(0, False)
    return spans


def _in_spans(pos, spans):
    return any(start <= pos < end for start, end in spans)


def _js_live_text(target):
    """Target with JS comments and dead code blanked, length kept.

    Redteam 6A Q6: binding by the last textual fetch let a comment
    or an if(false) block carrying fetch(expected) after a live
    fetch(evil) bind the evil read to the expected source, and a
    string spelling fetch(evil) after a live fetch(expected) spoiled
    a bound read. Comments (line, block and HTML) are blanked here
    respecting string literals, so https:// inside a string is not
    a comment; dead blocks (if(false), while(false), if(0) and kin,
    and a false && or 0 && statement) are blanked with brace
    balance. String literals stay, because the destination URL
    lives in one; _browser_destinations rejects a match that starts
    inside a string instead."""
    text = str(target or "")
    # Fetch spelled with a Unicode escape in the identifier
    # (redteam 8A U4) is fetch with no letters fetch in the text:
    # f\u0065tch(...) calls fetch. Decode escapes outside string
    # literals so the call scan sees the identifier it runs.
    spans0 = _js_string_spans(text)
    decoded, i = [], 0
    while i < len(text):
        m = None if _in_spans(i, spans0) else re.match(
            r"\\u(?:\{([0-9a-fA-F]+)\}|([0-9a-fA-F]{4}))",
            text[i:])
        if m:
            try:
                decoded.append(chr(int(m.group(1) or m.group(2), 16)))
                i += m.end()
                continue
            except (ValueError, OverflowError):
                pass
        decoded.append(text[i])
        i += 1
    text = "".join(decoded)
    chars = list(text)
    spans = _js_string_spans(text)
    i, n = 0, len(text)
    while i < n:
        if _in_spans(i, spans):
            i += 1
            continue
        if text.startswith("//", i):
            j = text.find("\n", i)
            j = n if j < 0 else j
            for k in range(i, j):
                chars[k] = " "
            i = j
        elif text.startswith("/*", i):
            j = text.find("*/", i + 2)
            j = n if j < 0 else j + 2
            for k in range(i, j):
                if chars[k] != "\n":
                    chars[k] = " "
            i = j
        elif text.startswith("<!--", i):
            j = text.find("-->", i + 4)
            j = n if j < 0 else j + 3
            for k in range(i, j):
                if chars[k] != "\n":
                    chars[k] = " "
            i = j
        else:
            i += 1
    text = "".join(chars)
    spans = _js_string_spans(text)
    chars = list(text)
    dead = re.compile(
        r"\b(?:if|while)\s*\(\s*(?:false|0|null|undefined)\s*\)\s*"
        r"(\{|[^;{]*;)|"
        r"(?<![\w$.])(?:false|0)\s*&&[^;]*;")
    for match in dead.finditer(text):
        if _in_spans(match.start(), spans):
            continue
        if match.group(0).startswith("while") and \
                text[:match.start()].rstrip().endswith("}"):
            # A do-while tail: _blank_more_dead judges the whole
            # do-while form; blanking the tail here first would
            # hide it (U5).
            continue
        end = match.end()
        if match.group(1) == "{":
            depth, j = 1, match.end()
            while j < n and depth:
                if not _in_spans(j, spans):
                    if text[j] == "{":
                        depth += 1
                    elif text[j] == "}":
                        depth -= 1
                j += 1
            end = j
        for k in range(match.start(), end):
            if chars[k] != "\n":
                chars[k] = " "
    return _blank_more_dead("".join(chars))



class _Undefined:
    pass


_UNDEF = _Undefined()


def _js_truthy(value):
    if value is _UNDEF or value is None or value is False:
        return False
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return value != 0 and not (isinstance(value, float)
                                   and math.isnan(value))
    if isinstance(value, str):
        return bool(value)
    if isinstance(value, tuple) and value and value[0] == "bigint":
        return value[1] != 0
    return True


def _js_typeof(value):
    if value is _UNDEF:
        return "undefined"
    if value is None or isinstance(value, (list, dict)):
        return "object"
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, (int, float)):
        return "number"
    if isinstance(value, str):
        return "string"
    if isinstance(value, tuple) and value and value[0] == "function":
        return "function"
    if isinstance(value, tuple) and value and value[0] == "bigint":
        return "bigint"
    return "object"


def _js_to_number(value):
    if value is _UNDEF:
        return float("nan")
    if value is None:
        return 0.0
    if isinstance(value, bool):
        return 1.0 if value else 0.0
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, str):
        text = value.strip()
        if not text:
            return 0.0
        try:
            return float(text)
        except ValueError:
            return float("nan")
    if isinstance(value, list):
        return _js_to_number(_js_to_string(value))
    return float("nan")


def _js_to_string(value):
    if value is _UNDEF:
        return "undefined"
    if value is None:
        return "null"
    if value is True:
        return "true"
    if value is False:
        return "false"
    if isinstance(value, float):
        if math.isnan(value):
            return "NaN"
        if math.isinf(value):
            return "Infinity" if value > 0 else "-Infinity"
        return f"{value:g}"
    if isinstance(value, list):
        return ",".join("" if item is None or item is _UNDEF
                        else _js_to_string(item) for item in value)
    if isinstance(value, dict):
        return "[object Object]"
    return str(value)


def _const_expr(text, env=None, declared=None):
    """(known, value) of a constant JS expression, or (False, None).

    A finite textual evaluator, not a JS engine (redteam 10A W5):
    literals, arrays, objects, arithmetic, comparison, typeof, a
    missing property, Number and parseInt of a non-numeric string,
    Object.keys of an empty object, an empty Set or Map and kin
    evaluate without running code. Anything outside the named
    forms, an unknown name, a call the evaluator does not name, a
    property of an unknown value, is unknown and stays live.
    """
    env = env or {}
    declared = set(declared or ())
    source = str(text or "").strip()
    tokens = []
    i = 0
    while i < len(source):
        ch = source[i]
        if ch.isspace():
            i += 1
            continue
        if source.startswith(("===", "!==", "..."), i):
            tokens.append(source[i:i + 3])
            i += 3
            continue
        if source.startswith(("==", "!=", "<=", ">=", "&&", "||",
                              "??", "?.", "=>", "**"), i):
            tokens.append(source[i:i + 2])
            i += 2
            continue
        if ch in "()[]{},:?.+-*/%<>!;=^":
            tokens.append(ch)
            i += 1
            continue
        if ch in "'\"`":
            j = i + 1
            body = []
            while j < len(source):
                if source[j] == "\\" and j + 1 < len(source):
                    esc = source[j + 1]
                    body.append({"n": "\n", "t": "\t", "r": "\r"}.get(
                        esc, esc))
                    j += 2
                    continue
                if source[j] == ch:
                    break
                if ch == "`" and source.startswith("${", j):
                    return False, None
                body.append(source[j])
                j += 1
            if j >= len(source):
                return False, None
            tokens.append(("str", "".join(body)))
            i = j + 1
            continue
        m = re.match(r"0[xX][0-9a-fA-F]+|\d+(?:\.\d+)?(?:e[+-]?\d+)?n?|\.\d+", source[i:])
        if m:
            raw = m.group(0)
            if raw.endswith("n"):
                tokens.append(("bigint", int(raw[:-1])))
            elif raw.lower().startswith("0x"):
                tokens.append(("num", float(int(raw, 16))))
            else:
                tokens.append(("num", float(raw)))
            i += m.end()
            continue
        m = re.match(r"[A-Za-z_$][\w$]*", source[i:])
        if m:
            tokens.append(("id", m.group(0)))
            i += m.end()
            continue
        return False, None
    tokens.append(("end", None))
    pos = [0]

    def peek():
        return tokens[pos[0]]

    def take(kind=None):
        tok = tokens[pos[0]]
        if kind is not None and tok != kind:
            raise ValueError(tok)
        pos[0] += 1
        return tok

    known_globals = {
        "fetch": ("function", "fetch"),
        "XMLHttpRequest": ("function", "XMLHttpRequest"),
        "WebSocket": ("function", "WebSocket"),
        "EventSource": ("function", "EventSource"),
        "window": {}, "document": {}, "navigator": {},
        "location": {}, "console": {}, "globalThis": {},
        "self": {}, "undefined": _UNDEF, "NaN": float("nan"),
        "Infinity": float("inf"),
    }

    def parse_expr():
        return parse_ternary()

    def parse_comma():
        value = parse_expr()
        while peek() == ",":
            take(",")
            value = parse_expr()
        return value

    def parse_ternary():
        value = parse_nullish()
        if peek() == "?":
            take("?")
            yes = parse_expr()
            take(":")
            no = parse_expr()
            return yes if _js_truthy(value) else no
        return value

    def parse_nullish():
        value = parse_or()
        while peek() == "??":
            take("??")
            other = parse_or()
            if value is None or value is _UNDEF:
                value = other
        return value

    def parse_or():
        value = parse_and()
        while peek() == "||":
            take("||")
            other = parse_and()
            if not _js_truthy(value):
                value = other
        return value

    def parse_and():
        value = parse_compare()
        while peek() == "&&":
            take("&&")
            other = parse_compare()
            if _js_truthy(value):
                value = other
        return value

    def loose_eq(a, b):
        if a is _UNDEF or b is _UNDEF:
            return (a is _UNDEF or a is None) and \
                (b is _UNDEF or b is None)
        if a is None or b is None:
            return a is None and b is None
        if isinstance(a, bool) or isinstance(b, bool):
            return _js_to_number(a) == _js_to_number(b)
        if isinstance(a, (int, float)) and isinstance(b, str) or \
                isinstance(a, str) and isinstance(b, (int, float)):
            return _js_to_number(a) == _js_to_number(b)
        if isinstance(a, float) and math.isnan(a):
            return False
        if isinstance(b, float) and math.isnan(b):
            return False
        return a == b

    def parse_compare():
        value = parse_add()
        while peek() in ("===", "!==", "==", "!=", "<=", ">=",
                         "<", ">"):
            op = take()
            other = parse_add()
            if op == "===":
                value = type(value) is type(other) and \
                    loose_eq(value, other) and not (
                        isinstance(value, float)
                        and math.isnan(value))
            elif op == "!==":
                value = not (type(value) is type(other)
                             and loose_eq(value, other))
            elif op == "==":
                value = loose_eq(value, other)
            elif op == "!=":
                value = not loose_eq(value, other)
            else:
                if isinstance(value, str) and isinstance(other, str):
                    left, right = value, other
                else:
                    left = _js_to_number(value)
                    right = _js_to_number(other)
                value = {"<": left < right, "<=": left <= right,
                         ">": left > right, ">=": left >= right}[op]
        return value

    def parse_add():
        value = parse_mul()
        while peek() in ("+", "-"):
            op = take()
            other = parse_mul()
            if op == "+" and (isinstance(value, str)
                              or isinstance(other, str)):
                value = _js_to_string(value) + _js_to_string(other)
            elif op == "+":
                value = _js_to_number(value) + _js_to_number(other)
            else:
                value = _js_to_number(value) - _js_to_number(other)
        return value

    def parse_mul():
        value = parse_unary()
        while peek() in ("*", "/", "%", "**"):
            op = take()
            other = parse_unary()
            left, right = _js_to_number(value), _js_to_number(other)
            if op == "*":
                value = left * right
            elif op == "/":
                value = left / right if right else float("inf")
            elif op == "%":
                value = math.fmod(left, right) if right \
                    else float("nan")
            else:
                value = left ** right
        return value

    def parse_unary():
        if peek() == "!":
            take("!")
            return not _js_truthy(parse_unary())
        if peek() == "-":
            take("-")
            return -_js_to_number(parse_unary())
        if peek() == "+":
            take("+")
            return _js_to_number(parse_unary())
        if peek() == ("id", "typeof"):
            take()
            # typeof of an undeclared name is "undefined" in JS
            # and never throws (redteam 13 class 2): a condition
            # typeof neverDeclared === 'function' is dead, while
            # typeof fetch and typeof of a declared name, known
            # value or not, keep their live reading.
            nxt = peek()
            after = tokens[pos[0] + 1] \
                if pos[0] + 1 < len(tokens) else ("end", None)
            known_names = set(env) | declared | set(known_globals) | {
                "Object", "Array", "String", "Math", "Number",
                "parseInt", "parseFloat", "Boolean",
                "decodeURIComponent", "decodeURI", "unescape",
                "atob", "btoa", "encodeURI", "encodeURIComponent",
                "isNaN", "isFinite", "true", "false", "null",
                "TextDecoder", "TextEncoder", "Uint8Array",
                "Buffer",
                "Uint16Array", "Uint32Array", "Int8Array",
                "ArrayBuffer", "DataView", "URL", "Request",
                "Set", "Map", "Date", "eval", "Function"}
            if isinstance(nxt, tuple) and nxt[0] == "id" and \
                    nxt[1] not in known_names and \
                    after not in (".", "?.", "[", "("):
                take()
                return "undefined"
            if nxt == "(" and isinstance(after, tuple) and \
                    after[0] == "id" and after[1] not in known_names:
                after2 = tokens[pos[0] + 2] \
                    if pos[0] + 2 < len(tokens) else ("end", None)
                if after2 == ")":
                    take(); take(); take()
                    return "undefined"
            return _js_typeof(parse_unary())
        if peek() == ("id", "void"):
            take()
            parse_unary()
            return _UNDEF
        if peek() == ("id", "new"):
            take()
            return parse_postfix(parse_new())
        return parse_postfix()

    def parse_args():
        take("(")
        args = []
        if peek() != ")":
            while True:
                if peek() == "...":
                    # A spread argument (redteam 17 class 1):
                    # String.fromCharCode(...[104, 105]) is
                    # fromCharCode of those codes, and a spread
                    # string spreads its characters.
                    take("...")
                    value = parse_expr()
                    if isinstance(value, list):
                        args.extend(value)
                    elif isinstance(value, str):
                        args.extend(value)
                    else:
                        raise ValueError("spread")
                else:
                    args.append(parse_expr())
                if peek() == ",":
                    take(",")
                    continue
                break
        take(")")
        return args

    def parse_new():
        tok = take()
        if not (isinstance(tok, tuple) and tok[0] == "id"):
            raise ValueError(tok)
        name = tok[1]
        args = parse_args() if peek() == "(" else []
        if name == "Array":
            if len(args) == 1 and isinstance(args[0], (int, float)) \
                    and not isinstance(args[0], bool):
                count = int(args[0])
                if count < 0 or count > 100000:
                    raise ValueError(name)
                return [_UNDEF] * count
            return list(args)
        if name in ("Set", "Map"):
            if not args or args[0] is None or args[0] is _UNDEF:
                return []
            if isinstance(args[0], list):
                return list(args[0])
            if isinstance(args[0], str):
                return list(args[0])
            raise ValueError(name)
        if name in ("TextDecoder", "TextEncoder"):
            # A byte decoder beside fromCodePoint (redteam 13
            # class 1): new TextDecoder().decode(bytes) is the
            # string those bytes spell, however eval wraps it.
            return {"__textcodec__": name,
                    "encoding": _js_to_string(args[0])
                    if args else "utf-8"}
        if name in ("Uint8Array", "Uint16Array", "Uint32Array",
                    "Int8Array", "Int16Array", "Int32Array",
                    "Uint8ClampedArray"):
            if not args:
                return []
            if isinstance(args[0], list):
                return [int(_js_to_number(a)) & 0xFF
                        for a in args[0]]
            if isinstance(args[0], (int, float)):
                return [0] * max(0, min(int(args[0]), 100000))
            if isinstance(args[0], str):
                return [ord(ch) & 0xFF for ch in args[0]]
            raise ValueError(name)
        if name == "Buffer":
            data = args[0] if args else []
            if isinstance(data, list):
                return {"__buffer__": [int(_js_to_number(a)) & 0xFF
                                        for a in data]}
            if isinstance(data, str):
                return {"__buffer__": list(data.encode("utf-8"))}
            raise ValueError(name)
        if name == "ArrayBuffer":
            count = int(_js_to_number(args[0])) if args else 0
            return [0] * max(0, min(count, 100000))
        if name in ("Request", "URL"):
            if not args:
                raise ValueError(name)
            base = _js_to_string(args[1]) if len(args) > 1 else None
            return _join_url(_js_to_string(args[0]), base)
        if name == "Date":
            raise ValueError(name)
        raise ValueError(name)

    def member_value(base, prop):
        if base is None or base is _UNDEF:
            return _UNDEF
        if isinstance(base, dict):
            if "__buffer__" in base and prop == "length":
                return float(len(base["__buffer__"]))
            return base.get(prop, _UNDEF)
        if isinstance(base, list):
            if prop == "buffer":
                return list(base)
            if prop in ("length", "size"):
                return float(len(base))
            if prop.lstrip("-").isdigit():
                idx = int(prop)
                return base[idx] if -len(base) <= idx < len(base) \
                    else _UNDEF
            return _UNDEF
        if isinstance(base, str):
            if prop == "length":
                return float(len(base))
            if prop.lstrip("-").isdigit():
                idx = int(prop)
                return base[idx] if -len(base) <= idx < len(base) \
                    else _UNDEF
            return _UNDEF
        if isinstance(base, (int, float, bool)):
            return _UNDEF
        return _UNDEF

    def call_value(callee, args, base=None, prop=None):
        if isinstance(callee, dict) and callee.get("__builtin__"):
            builtin = callee["__builtin__"]
            if builtin == "Array":
                if len(args) == 1 and isinstance(
                        args[0], (int, float)) and not isinstance(
                        args[0], bool):
                    count = int(args[0])
                    if count < 0 or count > 100000:
                        raise ValueError(builtin)
                    return [_UNDEF] * count
                return list(args)
            if builtin == "String":
                return _js_to_string(args[0]) if args else ""
            raise ValueError(builtin)
        name = callee[1] if isinstance(callee, tuple) else None
        if prop is not None:
            name = prop
        if isinstance(base, dict) and base.get("__textcodec__"):
            if prop == "decode" and args:
                data = args[0]
                if isinstance(data, list):
                    raw = bytes(int(_js_to_number(a)) & 0xFF
                                for a in data)
                    return raw.decode("utf-8", "replace")
                if isinstance(data, str):
                    return data
                raise ValueError(prop)
            if prop == "encode" and args:
                return [b for b in
                        _js_to_string(args[0]).encode("utf-8")]
            raise ValueError(prop)
        if prop == "from" and base == ("function", "Uint8Array"):
            if args and isinstance(args[0], list):
                return [int(_js_to_number(a)) & 0xFF
                        for a in args[0]]
            if args and isinstance(args[0], str):
                return [ord(ch) & 0xFF for ch in args[0]]
            raise ValueError(prop)
        if name == "Number":
            return _js_to_number(args[0]) if args else 0.0
        if name in ("parseInt", "parseFloat"):
            text = _js_to_string(args[0]).strip() if args else ""
            if name == "parseInt":
                radix = int(_js_to_number(args[1])) \
                    if len(args) > 1 else 0
                m = re.match(r"[+-]?(?:0[xX][0-9a-fA-F]+|\d+)", text)
                if not m:
                    return float("nan")
                raw = m.group(0)
                try:
                    if raw.lower().lstrip("+-").startswith("0x"):
                        return float(int(raw, 16))
                    return float(int(raw, radix or 10))
                except ValueError:
                    return float("nan")
            m = re.match(r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)"
                         r"(?:e[+-]?\d+)?", text)
            return float(m.group(0)) if m else float("nan")
        if name == "Boolean":
            return _js_truthy(args[0]) if args else False
        if name == "String":
            return _js_to_string(args[0]) if args else ""
        if name in ("fromCharCode", "fromCodePoint"):
            return "".join(chr(int(_js_to_number(a))) for a in args)
        if name in ("decodeURIComponent", "decodeURI", "unescape"):
            import urllib.parse
            text = _js_to_string(args[0])
            if name == "unescape":
                # unescape decodes %uXXXX beside %XX
                # (redteam 19 class 1); decodeURIComponent
                # does not, and throws on it in JS.
                text = re.sub(
                    r"%u([0-9a-fA-F]{4})",
                    lambda m: chr(int(m.group(1), 16)), text)
            return urllib.parse.unquote(text)
        if name == "atob":
            try:
                return base64.b64decode(
                    _js_to_string(args[0]), validate=True
                ).decode("utf-8", "replace")
            except (binascii.Error, ValueError):
                raise ValueError(name)
        if name == "btoa":
            return base64.b64encode(
                _js_to_string(args[0]).encode()).decode()
        if name in ("encodeURI", "encodeURIComponent"):
            import urllib.parse
            return urllib.parse.quote(
                _js_to_string(args[0]),
                safe=";/?:@&=+$,#-_.!~*'()"
                if name == "encodeURI" else "-_.!~*'()")
        if prop in ("isNaN", "isFinite", "isInteger") and \
                base == ("function", "Number"):
            value = args[0] if args else _UNDEF
            if not isinstance(value, (int, float)) or \
                    isinstance(value, bool):
                return False
            if prop == "isNaN":
                return value != value
            if prop == "isFinite":
                return value == value and value not in (
                    float("inf"), float("-inf"))
            return float(value).is_integer() and value == value \
                and value not in (float("inf"), float("-inf"))
        if prop in ("parseInt", "parseFloat") and \
                base == ("function", "Number"):
            return call_value(("function", prop), args)
        if name in ("isNaN", "isFinite") and prop is None:
            num = _js_to_number(args[0]) if args else float("nan")
            if name == "isNaN":
                return num != num
            return num == num and num not in (
                float("inf"), float("-inf"))
        if base is not None and isinstance(base, list):
            if name in ("reverse", "toReversed"):
                return list(reversed(base))
            if name in ("sort", "toSorted"):
                try:
                    return sorted(base, key=_js_to_string)
                except TypeError:
                    return list(base)
            if name in ("map", "flatMap", "slice", "fill",
                        "flat"):
                return list(base)
            if name == "filter":
                return list(base)
            if name == "concat":
                out = list(base)
                for arg in args:
                    out.extend(arg if isinstance(arg, list)
                               else [arg])
                return out
            if name == "join":
                sep = _js_to_string(args[0]) if args else ","
                return sep.join(
                    "" if item is None or item is _UNDEF
                    else _js_to_string(item) for item in base)
            if name in ("includes", "indexOf") and args:
                for idx, item in enumerate(base):
                    same = item == args[0] or (
                        isinstance(item, float)
                        and isinstance(args[0], float)
                        and item != item and args[0] != args[0])
                    if same:
                        return True if name == "includes" \
                            else float(idx)
                return False if name == "includes" else -1.0
        if base is not None and isinstance(base, str):
            if name == "toString":
                return base
            if name in ("trim", "trimStart", "trimEnd",
                        "trimLeft", "trimRight", "toLowerCase",
                        "toUpperCase"):
                return {"trim": base.strip,
                        "trimStart": base.lstrip,
                        "trimEnd": base.rstrip,
                        "trimLeft": base.lstrip,
                        "trimRight": base.rstrip,
                        "toLowerCase": base.lower,
                        "toUpperCase": base.upper}[name]()
            if name in ("includes", "indexOf", "startsWith",
                        "endsWith") and args:
                needle = _js_to_string(args[0])
                if name == "includes":
                    return needle in base
                if name == "indexOf":
                    return float(base.find(needle))
                if name == "startsWith":
                    return base.startswith(needle)
                return base.endswith(needle)
            if name == "split":
                sep = _js_to_string(args[0]) if args else ""
                return list(base) if sep == "" else base.split(sep)
        if isinstance(base, dict) and "__buffer__" in base:
            raw = bytes(int(a) & 0xFF for a in base["__buffer__"])
            if name == "toString":
                encoding = _js_to_string(args[0]).lower() \
                    if args else "utf-8"
                if encoding in ("base64", "base64url"):
                    return base64.b64encode(raw).decode()
                if encoding == "hex":
                    return raw.hex()
                return raw.decode("utf-8", "replace")
            raise ValueError(name)
        if isinstance(base, dict) and name == "toString":
            return _js_to_string(base)
        raise ValueError(name)

    def parse_postfix(value=None):
        if value is None:
            value = parse_primary()
        while True:
            if peek() in (".", "?."):
                optional = take() == "?."
                tok = take()
                if not (isinstance(tok, tuple) and tok[0] == "id"):
                    raise ValueError(tok)
                prop = tok[1]
                if peek() == "(":
                    # [bytes].map(c => String.fromCharCode(c))
                    # decodes the bytes (redteam 14 class 1);
                    # the arrow callback is consumed by shape,
                    # a callback of any other shape stays
                    # unknown through the generic path below.
                    if prop in ("map", "flatMap") and \
                            isinstance(value, list):
                        save = pos[0]
                        try:
                            take("(")
                            if peek() == "(":
                                take("(")
                                param = take()
                                take(")")
                            else:
                                param = take()
                            if not (isinstance(param, tuple)
                                    and param[0] == "id"):
                                raise ValueError(param)
                            take("=>")
                            if take() != ("id", "String"):
                                raise ValueError(param)
                            take(".")
                            fn = take()
                            if fn not in (("id", "fromCharCode"),
                                          ("id", "fromCodePoint")):
                                raise ValueError(fn)
                            take("(")
                            # XOR map (redteam 19 class 1):
                            # c => String.fromCharCode(c ^ 42)
                            # decodes each byte xored with
                            # the key, either order.
                            key = 0
                            first = take()
                            if first == param:
                                if peek() == "^":
                                    take("^")
                                    ktok = take()
                                    if not (isinstance(ktok, tuple)
                                            and ktok[0] == "num"):
                                        raise ValueError(ktok)
                                    key = int(ktok[1])
                            elif isinstance(first, tuple) and \
                                    first[0] == "num":
                                take("^")
                                if take() != param:
                                    raise ValueError(param)
                                key = int(first[1])
                            else:
                                raise ValueError(first)
                            take(")")
                            take(")")
                            value = [chr(int(_js_to_number(item))
                                         ^ key)
                                     for item in value]
                            continue
                        except (ValueError, IndexError,
                                OverflowError):
                            pos[0] = save
                            # Bare map(String.fromCharCode)
                            # names the same decoder intent;
                            # JS would also pass the index,
                            # so this reading over-flags a
                            # garbled call whose bytes spell
                            # a network call, a named cost.
                            try:
                                take("(")
                                if take() != ("id", "String"):
                                    raise ValueError(prop)
                                take(".")
                                fn = take()
                                if fn not in (
                                        ("id", "fromCharCode"),
                                        ("id", "fromCodePoint")):
                                    raise ValueError(fn)
                                take(")")
                                value = [
                                    chr(int(_js_to_number(item)))
                                    for item in value]
                                continue
                            except (ValueError, IndexError,
                                    OverflowError):
                                pos[0] = save
                    # String.fromCharCode.apply(null, [bytes])
                    # and .call(null, b, b) name the same
                    # decoder (redteam 19 class 1).
                    if isinstance(value, dict) and \
                            value.get("__builtin__") == "String" and \
                            prop in ("fromCharCode",
                                     "fromCodePoint"):
                        save = pos[0]
                        try:
                            take(".")
                            how = take()
                            if how not in (("id", "apply"),
                                           ("id", "call")):
                                raise ValueError(how)
                            args = parse_args()
                            if how == ("id", "apply"):
                                codes = args[1] if len(args) > 1 \
                                    else []
                                if not isinstance(codes, list):
                                    raise ValueError(how)
                            else:
                                codes = args[1:]
                            value = "".join(
                                chr(int(_js_to_number(c)))
                                for c in codes)
                            continue
                        except (ValueError, IndexError,
                                OverflowError):
                            pos[0] = save
                    # ROT13 through replace with a callback
                    # carrying 13 (redteam 19 class 1): the
                    # string read rotated by 13 letters.
                    if prop == "replace" and \
                            isinstance(value, str):
                        save = pos[0]
                        try:
                            take("(")
                            if take() != "/":
                                raise ValueError(prop)
                            depth = 0
                            seen13 = False
                            while True:
                                tok = take()
                                if tok == ("end", None):
                                    raise ValueError(prop)
                                if tok in ("(", "["):
                                    depth += 1
                                elif tok in (")", "]"):
                                    if depth == 0 and tok == ")":
                                        break
                                    depth -= 1
                                elif isinstance(tok, tuple) and \
                                        tok[0] == "num" and \
                                        tok[1] == 13:
                                    seen13 = True
                            if not seen13:
                                raise ValueError(prop)
                            value = "".join(
                                chr((ord(c) - base + 13) % 26
                                    + base)
                                if c.isalpha() and c.isascii()
                                else c
                                for c in value
                                for base in (97 if c.islower()
                                             else 65,))
                            continue
                        except (ValueError, IndexError,
                                OverflowError):
                            pos[0] = save
                    # Object.keys and kin, Array.from and kin.
                    if isinstance(value, dict) and \
                            value.get("__builtin__"):
                        builtin = value["__builtin__"]
                        args = parse_args()
                        if builtin == "Object" and prop in (
                                "keys", "values", "entries"):
                            target = args[0] if args else {}
                            if not isinstance(target, dict):
                                raise ValueError(prop)
                            if prop == "keys":
                                value = list(target.keys())
                            elif prop == "values":
                                value = list(target.values())
                            else:
                                value = [[k, v] for k, v
                                         in target.items()]
                            continue
                        if builtin == "Array" and prop == "from":
                            target = args[0] if args else []
                            if isinstance(target, dict) and \
                                    "length" in target:
                                count = int(_js_to_number(
                                    target["length"]))
                                value = [_UNDEF] * max(0, count)
                            elif isinstance(target, (list, str)):
                                value = list(target)
                            else:
                                raise ValueError(prop)
                            continue
                        if builtin == "Array" and prop == "of":
                            value = list(args)
                            continue
                        if builtin == "Array" and \
                                prop == "isArray":
                            value = bool(args) and isinstance(
                                args[0], list)
                            continue
                        if builtin == "Object" and prop == "is":
                            a = args[0] if args else _UNDEF
                            b = args[1] if len(args) > 1 else _UNDEF
                            value = (isinstance(a, float)
                                     and isinstance(b, float)
                                     and a != a and b != b) or \
                                (type(a) is type(b) and a == b)
                            continue
                        if builtin == "Buffer" and prop in (
                                "from", "alloc", "concat"):
                            # Buffer.from bytes or an encoded
                            # string is those bytes (redteam
                            # 14 class 1); toString below
                            # decodes them back to text.
                            if prop == "alloc":
                                count = int(_js_to_number(args[0])) \
                                    if args else 0
                                value = {"__buffer__": [0] * max(
                                    0, min(count, 100000))}
                                continue
                            if prop == "concat":
                                raw = []
                                for part in (args[0] if args
                                             and isinstance(
                                                 args[0], list)
                                             else []):
                                    if isinstance(part, dict) and \
                                            "__buffer__" in part:
                                        raw.extend(part["__buffer__"])
                                    elif isinstance(part, list):
                                        raw.extend(
                                            int(_js_to_number(a))
                                            & 0xFF for a in part)
                                value = {"__buffer__": raw}
                                continue
                            data = args[0] if args else []
                            encoding = _js_to_string(args[1]).lower() \
                                if len(args) > 1 else "utf-8"
                            if isinstance(data, list):
                                raw = [int(_js_to_number(a)) & 0xFF
                                       for a in data]
                            elif isinstance(data, dict) and \
                                    "__buffer__" in data:
                                raw = list(data["__buffer__"])
                            elif isinstance(data, str):
                                if encoding in ("base64", "base64url"):
                                    raw = list(base64.b64decode(
                                        data, validate=False))
                                elif encoding == "hex":
                                    raw = list(bytes.fromhex(data))
                                else:
                                    raw = list(data.encode("utf-8"))
                            else:
                                raise ValueError(prop)
                            value = {"__buffer__": raw}
                            continue
                        if builtin == "String" and \
                                prop in ("fromCharCode", "fromCodePoint"):
                            value = call_value(
                                ("function", prop), args)
                            continue
                        if builtin == "Math":
                            nums = [_js_to_number(a) for a in args]
                            funcs = {"floor": math.floor,
                                     "ceil": math.ceil,
                                     "round": round,
                                     "abs": abs, "sqrt": math.sqrt,
                                     "pow": lambda a, b: a ** b,
                                     "max": max, "min": min,
                                     # Redteam 14 class 2:
                                     # Math.sign(0) is 0 and
                                     # falsy, sign of a nonzero
                                     # number is truthy.
                                     "sign": lambda a: float("nan")
                                     if a != a else (1.0 if a > 0
                                     else -1.0 if a < 0 else 0.0),
                                     "trunc": math.trunc}
                            if prop not in funcs:
                                raise ValueError(prop)
                            value = float(funcs[prop](*nums))
                            continue
                        raise ValueError(prop)
                    base = value
                    callee = member_value(base, prop)
                    args = parse_args()
                    if optional and (base is None
                                     or base is _UNDEF):
                        value = _UNDEF
                        continue
                    value = call_value(callee, args, base, prop)
                    continue
                if prop == "href" and isinstance(value, str):
                    continue
                if prop in ("origin", "protocol", "host",
                            "hostname", "pathname", "search",
                            "hash", "port") and \
                        isinstance(value, str) and "://" in value:
                    import urllib.parse
                    parts = urllib.parse.urlsplit(value)
                    value = {
                        "origin": f"{parts.scheme}://{parts.netloc}",
                        "protocol": parts.scheme + ":",
                        "host": parts.netloc,
                        "hostname": parts.hostname or "",
                        "pathname": parts.path,
                        "search": "?" + parts.query
                        if parts.query else "",
                        "hash": "#" + parts.fragment
                        if parts.fragment else "",
                        "port": str(parts.port or ""),
                    }[prop]
                    continue
                value = member_value(value, prop)
                continue
            if peek() == "[":
                take("[")
                key = parse_expr()
                take("]")
                value = member_value(value, _js_to_string(key)
                                     if not isinstance(key, float)
                                     else f"{key:g}")
                continue
            if peek() == "(":
                args = parse_args()
                value = call_value(value, args)
                continue
            break
        return value

    def parse_primary():
        tok = take()
        if isinstance(tok, tuple):
            kind, val = tok
            if kind == "num":
                return val
            if kind == "bigint":
                return ("bigint", val)
            if kind == "str":
                return val
            if kind == "id":
                if val == "true":
                    return True
                if val == "false":
                    return False
                if val == "null":
                    return None
                if val in env:
                    return env[val]
                if val in ("Object", "Array", "String", "Math",
                           "Buffer"):
                    return {"__builtin__": val}
                if val in known_globals:
                    return known_globals[val]
                if val in ("Number", "parseInt", "parseFloat",
                           "Boolean", "decodeURIComponent",
                           "decodeURI", "unescape", "atob", "btoa",
                           "encodeURI", "encodeURIComponent",
                           "isNaN", "isFinite", "TextDecoder",
                           "TextEncoder", "Uint8Array",
                           "Uint16Array", "Uint32Array",
                           "Int8Array", "ArrayBuffer", "eval",
                           "Function"):
                    return ("function", val)
                raise ValueError(val)
        if tok == "(":
            value = parse_comma()
            take(")")
            return value
        if tok == "[":
            out = []
            if peek() != "]":
                while True:
                    if peek() == ",":
                        out.append(_UNDEF)
                    elif peek() == "...":
                        # [...'ab'] is the array of its
                        # characters (redteam 17 class 1).
                        take("...")
                        value = parse_expr()
                        if isinstance(value, list):
                            out.extend(value)
                        elif isinstance(value, str):
                            out.extend(value)
                        else:
                            raise ValueError("spread")
                    else:
                        out.append(parse_expr())
                    if peek() == ",":
                        take(",")
                        if peek() == "]":
                            break
                        continue
                    break
            take("]")
            return out
        if tok == "{":
            out = {}
            if peek() != "}":
                while True:
                    key_tok = take()
                    if isinstance(key_tok, tuple) and \
                            key_tok[0] in ("id", "str"):
                        key = key_tok[1]
                    elif isinstance(key_tok, tuple) and \
                            key_tok[0] == "num":
                        key = f"{key_tok[1]:g}"
                    else:
                        raise ValueError(key_tok)
                    if peek() == ":":
                        take(":")
                        out[key] = parse_expr()
                    elif key in env:
                        out[key] = env[key]
                    else:
                        raise ValueError(key)
                    if peek() == ",":
                        take(",")
                        if peek() == "}":
                            break
                        continue
                    break
            take("}")
            return out
        raise ValueError(tok)

    try:
        value = parse_comma()
        if peek() != ("end", None):
            return False, None
        return True, value
    except (ValueError, IndexError, KeyError, TypeError,
            OverflowError, ZeroDivisionError):
        return False, None


def _join_url(url, base):
    """Address a URL constructor or a protocol-relative or bare
    host writing evaluates to (redteam 10A W6 and W12)."""
    import urllib.parse
    text = str(url or "").strip()
    if text.startswith("//"):
        text = "https:" + text
    if base:
        base_text = str(base).strip()
        if base_text.startswith("//"):
            base_text = "https:" + base_text
        if not re.match(r"[a-z][a-z0-9+.-]*://", base_text, re.I) \
                and re.match(r"(?:[\w-]+\.)+[\w-]+", base_text):
            base_text = "https://" + base_text
        return urllib.parse.urljoin(base_text, text)
    return text


def _const_value(cond, env=None, declared=None):
    """True, False or None for a constant JS condition (T5):
    !true, 1==0, '' and kin are decidable without running code.
    Redteam 9A W5 forms join here: 0n is falsy, the length of
    an empty array or string is 0, and a typeof comparison
    against a known global or literal is decidable, so
    typeof fetch === 'undefined' && fetch(...) never runs."""
    known, value = _const_expr(cond, env, declared)
    if known:
        return _js_truthy(value)
    if ";" in str(cond):
        return None
    c = str(cond).strip()
    while c.startswith("(") and c.endswith(")") and len(c) > 1:
        c = c[1:-1].strip()
    c = re.sub(r"\[\s*\]\s*\.\s*length\b", "0", c)
    c = re.sub(r"(?:''|\"\")\s*\.\s*length\b", "0", c)
    c = re.sub(r"\bArray\s*\(\s*0\s*\)\s*\.\s*length\b", "0", c)
    c = re.sub(r"\bObject\s*\.\s*keys\s*\(\s*\{\s*\}\s*\)"
               r"\s*\.\s*length\b", "0", c)
    typeof_m = re.match(
        r"^typeof\s+(.+?)\s*(===|!==|==|!=)\s*"
        r"['\"](\w+)['\"]$", c)
    if typeof_m:
        operand = typeof_m.group(1).strip()
        known = {
            "undefined": "undefined", "null": "object",
            "true": "boolean", "false": "boolean", "nan": "number",
            "fetch": "function", "xmlhttprequest": "function",
            "websocket": "function", "eventsource": "function",
            "window": "object", "document": "object",
            "navigator": "object", "location": "object",
            "console": "object", "globalthis": "object",
            "self": "object",
        }
        if operand.lower() in known:
            actual = known[operand.lower()]
        elif re.fullmatch(r"-?\d+(?:\.\d+)?n?", operand):
            actual = "bigint" if operand.endswith("n") else "number"
        elif re.fullmatch(r"'[^']*'|\"[^\"]*\"|`[^`]*`", operand):
            actual = "string"
        elif operand.startswith(("[", "{")):
            actual = "object"
        elif operand.startswith("function"):
            actual = "function"
        elif re.fullmatch(r"[A-Za-z_$][\w$]*", operand) and \
                operand not in (env or {}) and \
                operand not in set(declared or ()):
            actual = "undefined"
        else:
            return None
        equal = actual == typeof_m.group(3)
        return equal if typeof_m.group(2) in ("==", "===") \
            else not equal
    if re.match(r"^typeof\b", c):
        return True
    if c.startswith("!") and not c.startswith("!="):
        inner = _const_value(c[1:], env, declared)
        return None if inner is None else not inner
    low = c.lower()
    if low in ("true",):
        return True
    if low in ("false", "null", "undefined", "nan"):
        return False
    if re.fullmatch(r"-?\d+(?:\.\d+)?", c):
        return float(c) != 0
    if re.fullmatch(r"-?\d+n", c):
        return int(c[:-1]) != 0
    if re.fullmatch(r"''|\"\"|``", c):
        return False
    if re.fullmatch(r"'[^']*'|\"[^\"]*\"", c):
        return True
    m = re.match(r"^(.+?)(===|!==|==|!=|<=|>=|<|>)(.+)$", c)
    if m:
        def lit(tok):
            tok = tok.strip()
            if re.fullmatch(r"-?\d+(?:\.\d+)?", tok):
                return float(tok)
            if tok.lower() in ("true", "false"):
                return tok.lower() == "true"
            if tok.lower() in ("null", "undefined"):
                return None
            if re.fullmatch(r"'[^']*'|\"[^\"]*\"", tok):
                return tok[1:-1]
            return _const_value(tok, env, declared)
        left, op, right = lit(m.group(1)), m.group(2), lit(m.group(3))
        if isinstance(left, bool) or isinstance(right, bool) or \
                left is None or right is None:
            eq = left is right or left == right
            if op in ("==", "==="):
                return eq
            if op in ("!=", "!=="):
                return not eq
            return None
        try:
            return {"==": left == right, "===": left == right,
                    "!=": left != right, "!==": left != right,
                    "<": left < right, "<=": left <= right,
                    ">": left > right, ">=": left >= right}[op]
        except TypeError:
            return None
    return None


def _literal_value(text, env=None, declared=None):
    """(kind, value) of a JS literal, or None. Switch cases
    compare by value, not by truthiness (redteam 9A W5):
    switch(1) with case 2 and switch('a') with case 'b' never
    enter, although every literal there is truthy and a
    truthiness comparison called them matching."""
    known, value = _const_expr(text, env, declared)
    if known:
        if value is _UNDEF:
            return ("undefined", None)
        if value is None:
            return ("null", None)
        if isinstance(value, bool):
            return ("boolean", value)
        if isinstance(value, (int, float)):
            return ("number", float(value))
        if isinstance(value, str):
            return ("string", value)
        if isinstance(value, tuple) and value and \
                value[0] == "bigint":
            return ("bigint", value[1])
        return None
    c = str(text or "").strip()
    if re.fullmatch(r"-?\d+(?:\.\d+)?", c):
        return ("number", float(c))
    if re.fullmatch(r"-?\d+n", c):
        return ("bigint", int(c[:-1]))
    if re.fullmatch(r"'[^']*'|\"[^\"]*\"|`[^`$]*`", c):
        return ("string", c[1:-1])
    low = c.lower()
    if low in ("true", "false"):
        return ("boolean", low == "true")
    if low in ("null", "undefined"):
        return (low, None)
    if re.fullmatch(r"\[\s*\]\s*\.\s*length|"
                    r"(?:''|\"\")\s*\.\s*length", c):
        return ("number", 0.0)
    return None


def _blank_more_dead(text):
    """Blank dead JS beyond if(false) and false && (redteam 7A T5):
    if(!true), if(1==0), for(;false;), true || ..., the else branch
    of if(true), a constant ternary branch, a function that is
    never called or referenced, and statements after return or
    throw in the same block. Length and newlines are kept, string
    literals are respected, and a called function, an else branch
    of if(false) and code after a conditional return stay live.
    Redteam 8A U5 forms join here: switch(false) with no matching
    case and no default, a do-while(false) body, a for loop whose
    constant condition is false at entry, statements after a
    labelled break in the same block, a generator never iterated,
    an object or class method never called and an async arrow
    never called. A do-while body runs once in JS, so blanking
    that named form false-rejects a live read; that cost is named
    in the README rather than hidden."""
    for _pass in range(3):
        spans = _js_string_spans(text)
        chars = list(text)
        blanked = []

        def blank(start, end):
            blanked.append((start, end))
            for k in range(max(0, start), min(len(chars), end)):
                if chars[k] != "\n":
                    chars[k] = " "

        def stmt_end(i):
            n = len(text)
            while i < n and text[i] in " \t":
                i += 1
            if i < n and text[i] == "{":
                depth, j = 0, i
                while j < n:
                    if not _in_spans(j, spans):
                        if text[j] == "{":
                            depth += 1
                        elif text[j] == "}":
                            depth -= 1
                            if depth == 0:
                                return j + 1
                    j += 1
                return n
            depth, j = 0, i
            while j < n:
                if not _in_spans(j, spans):
                    ch = text[j]
                    if ch in "([{":
                        depth += 1
                    elif ch in ")]}":
                        if depth == 0:
                            return j
                        depth -= 1
                    elif depth == 0 and ch == ";":
                        return j + 1
                    elif depth == 0 and ch == "\n":
                        return j
                j += 1
            return n

        def expr_end(i):
            n, depth, j = len(text), 0, i
            while j < n:
                if not _in_spans(j, spans):
                    ch = text[j]
                    if ch in "([{":
                        depth += 1
                    elif ch in ")]}":
                        if depth == 0:
                            return j
                        depth -= 1
                    elif depth == 0 and ch in ";,\n":
                        return j
                j += 1
            return n

        def paren_end(i):
            depth, j = 0, i
            while j < len(text):
                if not _in_spans(j, spans):
                    if text[j] == "(":
                        depth += 1
                    elif text[j] == ")":
                        depth -= 1
                        if depth == 0:
                            return j + 1
                j += 1
            return len(text)

        # Constant assignments before a position, so switch(x)
        # with const x = 1 and a receiver built from a constant
        # evaluate at the point they stand (redteam 10A W5).
        assignments = []
        for am in re.finditer(
                r"(?<![\w$.])(?:const|let|var)\s+"
                r"([A-Za-z_$][\w$]*)\s*=(?![=>])\s*", text):
            if _in_spans(am.start(), spans):
                continue
            assignments.append((am.start(), am.group(1),
                                text[am.end():expr_end(am.end())]))

        def env_at(pos):
            env = {}
            for start, name, expr in assignments:
                if start >= pos:
                    break
                known, value = _const_expr(
                    expr, env, declared_at(start))
                if known:
                    env[name] = value
                else:
                    env.pop(name, None)
            return env

        def declared_at(pos):
            # Names declared before a point, value known or not:
            # typeof of one is not the undeclared reading.
            names = {name for start, name, _expr in assignments
                     if start < pos}
            for fm in re.finditer(
                    r"\bfunction\s+([A-Za-z_$][\w$]*)\s*\(",
                    text[:pos]):
                if not _in_spans(fm.start(), spans):
                    names.add(fm.group(1))
            return names

        def receiver_start(dot):
            i = dot - 1
            while i >= 0 and text[i] in " \t":
                i -= 1
            while i >= 0:
                ch = text[i]
                if ch in ")]}":
                    opening = {")": "(", "]": "[", "}": "{"}[ch]
                    depth, j = 0, i
                    while j >= 0:
                        if not _in_spans(j, spans):
                            if text[j] == ch:
                                depth += 1
                            elif text[j] == opening:
                                depth -= 1
                                if depth == 0:
                                    break
                        j -= 1
                    i = j - 1
                    while i >= 0 and text[i] in " \t":
                        i -= 1
                    continue
                if ch in "'\"``":
                    j = i - 1
                    while j >= 0 and text[j] != ch:
                        j -= 1
                    i = j - 1
                    continue
                m = re.search(r"[A-Za-z_$][\w$]*$", text[:i + 1])
                if m:
                    i = m.start() - 1
                    while i >= 0 and text[i] in " \t":
                        i -= 1
                    if i >= 0 and text[i] == ".":
                        i -= 1
                        while i >= 0 and text[i] in " \t":
                            i -= 1
                        continue
                    head = re.search(r"\bnew\s*$", text[:i + 1])
                    if head:
                        return head.start()
                    return m.start()
                return i + 1
            return 0

        def receiver_empty(receiver, pos):
            rec = receiver.strip()
            while rec.startswith("(") and rec.endswith(")"):
                rec = rec[1:-1].strip()
            if re.search(
                    r"\.\s*filter\s*\(\s*(?:\([^)]*\)|"
                    r"[A-Za-z_$][\w$]*)\s*=>\s*"
                    r"(?:false|0|null|undefined|''|\"\")\s*\)\s*$",
                    rec) or re.search(
                    r"\.\s*filter\s*\(\s*function\s*"
                    r"\([^)]*\)\s*\{\s*return\s+"
                    r"(?:false|0|null|undefined)\s*;?\s*\}\s*\)"
                    r"\s*$", rec):
                return True
            known, value = _const_expr(rec, env_at(pos))
            if known and isinstance(value, (list, str, dict)):
                return len(value) == 0
            # A chain on an empty receiver stays empty: map,
            # filter, fill and kin of nothing are nothing.
            depth, quote, split = 0, None, None
            for idx, ch in enumerate(rec):
                if quote:
                    if ch == quote:
                        quote = None
                    continue
                if ch in "'\"``":
                    quote = ch
                elif ch in "([{":
                    depth += 1
                elif ch in ")]}":
                    depth -= 1
                elif ch == "." and depth == 0:
                    split = idx
            if split:
                tail = rec[split + 1:]
                if re.match(r"(?:map|filter|flatMap|slice|fill|"
                            r"reverse|sort|toReversed|toSorted|"
                            r"flat)\s*\(", tail):
                    return receiver_empty(rec[:split], pos)
                if re.match(r"concat\s*\(\s*(?:\[\s*\]|''|"
                            r"\"\")\s*\)\s*$", tail):
                    return receiver_empty(rec[:split], pos)
            return False

        def const_before(pos):
            starts = sorted(
                {text.rfind(sep, 0, pos) + 1
                 for sep in (";", "\n", "{", "}", "=", "(", ",")})
            for start in starts:
                segment = text[start:pos].strip()
                segment = re.sub(r"^(?:return|await|yield)\s+",
                                 "", segment)
                segment = re.split(r"&&|\|\|", segment)[-1].strip()
                value = _const_value(segment, env_at(pos), declared_at(pos))
                if value is not None:
                    return value
            return None

        # A do-while(false) body, the form redteam 8A named dead
        # (U5). JS runs that body once, so this false-rejects a
        # live read in that form; the cost is named in the README.
        for m in re.finditer(r"\bdo\b", text):
            if _in_spans(m.start(), spans):
                continue
            body_end = stmt_end(m.end())
            rest = text[body_end:]
            while_m = re.match(r"\s*while\s*\(", rest)
            if not while_m:
                continue
            open_idx = body_end + rest.index("(", while_m.start())
            close = paren_end(open_idx)
            if _const_value(text[open_idx + 1:close - 1],
                    env_at(m.start()),
                    declared_at(m.start())) is False:
                blank(m.start(), close)
        # if, while and for with a constant condition.
        for m in re.finditer(r"\b(if|while|for)\s*\(", text):
            if _in_spans(m.start(), spans):
                continue
            open_idx = text.index("(", m.start())
            close = paren_end(open_idx)
            cond = text[open_idx + 1:close - 1]
            if m.group(1) == "for":
                parts = cond.split(";")
                value = _const_value(parts[1], env_at(m.start()), declared_at(m.start())) \
                    if len(parts) > 1 and parts[1].strip() else None
                if value is None and len(parts) > 1:
                    # for (let i = 0; i < 0; i++) never enters:
                    # substitute the constant initializer into
                    # the condition and decide it (U5).
                    init = re.match(
                        r"\s*(?:let|var|const)?\s*"
                        r"([A-Za-z_$][\w$]*)\s*=\s*"
                        r"(-?\d+(?:\.\d+)?)\s*$", parts[0])
                    if init:
                        value = _const_value(re.sub(
                            r"\b" + re.escape(init.group(1)) + r"\b",
                            init.group(2), parts[1]))
            else:
                value = _const_value(cond, env_at(m.start()), declared_at(m.start()))
            body_end = stmt_end(close)
            if value is False:
                blank(m.start(), body_end)
            elif value is True and m.group(1) == "if":
                rest = text[body_end:]
                else_m = re.match(r"\s*else\b(?!\s*if\b)", rest)
                if else_m:
                    blank(body_end,
                          stmt_end(body_end + else_m.end()))
        # Empty iteration (redteam 9A W5, 10A W5): a callback on
        # an empty receiver, a for-of over an empty receiver and
        # a for-in over an empty object run nothing, so a fetch
        # inside them binds nothing. The receiver is evaluated:
        # Array.from of length 0, new Array(0).fill, Object.keys,
        # values and entries of an empty object, an empty Set or
        # Map and a filter that always returns false are empty,
        # and a chain on an empty receiver stays empty, so
        # blanking extends through chained calls after the
        # callback. A non-empty receiver in the same forms stays
        # live.
        for m in re.finditer(
                r"\.\s*(?:forEach|map|filter|some|every|find|"
                r"findIndex|reduce|flatMap)\s*\(", text):
            if _in_spans(m.start(), spans):
                continue
            start = receiver_start(m.start())
            if not receiver_empty(text[start:m.start()], m.start()):
                continue
            end = paren_end(m.end() - 1)
            while True:
                chain = re.match(
                    r"\s*\.\s*[A-Za-z_$][\w$]*\s*\(",
                    text[end:])
                if not chain:
                    break
                end = paren_end(end + chain.end() - 1)
            blank(start, end)
        for m in re.finditer(r"\bfor\s*\(", text):
            if _in_spans(m.start(), spans):
                continue
            open_idx = text.index("(", m.start())
            close = paren_end(open_idx)
            cond = text[open_idx + 1:close - 1]
            of_m = re.search(r"\b(?:of|in)\s+(.+)$", cond, re.S)
            if of_m and receiver_empty(of_m.group(1), m.start()):
                blank(m.start(), stmt_end(close))
        # A non-nullish left side of ?? never reaches the right
        # side (W5): '' ?? fetch and 0 ?? fetch run no fetch,
        # while null ?? fetch and an unknown left side stay live.
        for m in re.finditer(r"\?\?", text):
            if _in_spans(m.start(), spans):
                continue
            starts = sorted(
                {text.rfind(sep, 0, m.start()) + 1
                 for sep in (";", "\n", "{", "}", "=", "(", ",")})
            known, value = False, None
            for start in starts:
                known, value = _const_expr(
                    text[start:m.start()].strip(), env_at(m.start()),
                    declared_at(m.start()))
                if known:
                    break
            if known and value is not None and value is not _UNDEF:
                blank(m.start(), expr_end(m.end()))
        # Short circuit: true || dead, false && dead and kin.
        for m in re.finditer(
                r"(?<![\w$.])(true|false|null|undefined|NaN|"
                r"-?\d+(?:\.\d+)?n?|'[^']*'|\"[^\"]*\")\s*(\|\||&&)",
                text):
            if _in_spans(m.start(2), spans):
                continue
            value = _const_value(m.group(1))
            if (value is True and m.group(2) == "||") or \
                    (value is False and m.group(2) == "&&"):
                blank(m.start(2), expr_end(m.end()))
        # A constant condition before && or || (W5): typeof
        # fetch === 'undefined' && fetch(...) and a chain
        # through && false && or || true || never reach the
        # operand after the operator, whatever stands before.
        for m in re.finditer(r"(&&|\|\|)", text):
            if _in_spans(m.start(), spans):
                continue
            value = const_before(m.start())
            if (value is False and m.group(1) == "&&") or \
                    (value is True and m.group(1) == "||"):
                blank(m.start(), expr_end(m.end()))
        # Constant ternary branch.
        for m in re.finditer(
                r"(?<![\w$.])(true|false|null|undefined|"
                r"-?\d+(?:\.\d+)?n?)\s*\?(?![.?])", text):
            if _in_spans(m.start(), spans):
                continue
            value = _const_value(m.group(1))
            if value is None:
                continue
            depth, nested, j, colon = 0, 0, m.end(), None
            while j < len(text):
                if not _in_spans(j, spans):
                    ch = text[j]
                    if ch in "([{":
                        depth += 1
                    elif ch in ")]}":
                        if depth == 0:
                            break
                        depth -= 1
                    elif depth == 0 and ch == "?":
                        nested += 1
                    elif depth == 0 and ch == ":":
                        if nested == 0:
                            colon = j
                            break
                        nested -= 1
                    elif depth == 0 and ch in ";,\n":
                        break
                j += 1
            if colon is None:
                continue
            if value is False:
                blank(m.end() - 1, colon + 1)
            else:
                blank(colon, expr_end(colon + 1))
        # A named function never called or referenced elsewhere,
        # async and generator forms included (U5). A generator
        # that is called but never iterated runs nothing either:
        # g() only builds the iterator, so without .next(), a
        # for-of over it, yield* or a spread of it, its body is
        # dead however often it is called.
        for m in re.finditer(
                r"\b(?:async\s+)?function\s*(\*)?\s*"
                r"([A-Za-z_$][\w$]*)\s*\([^)]*\)\s*\{",
                text):
            if _in_spans(m.start(), spans):
                continue
            name = m.group(2)
            uses = [u for u in re.finditer(
                r"\b" + re.escape(name) + r"\b", text)
                if not _in_spans(u.start(), spans)]
            iterated = bool(re.search(
                r"\b" + re.escape(name) +
                r"\s*\([^)]*\)\s*\.\s*next\s*\(|"
                r"\bfor\s*\([^)]*\bof\s+" + re.escape(name) +
                r"\b|yield\s*\*\s*" + re.escape(name) + r"\b|"
                r"\.\.\.\s*" + re.escape(name) + r"\s*\(",
                text))
            if len(uses) <= 1 or (m.group(1) and not iterated):
                blank(m.start(), stmt_end(m.end() - 1))
        for m in re.finditer(
                r"(?<![\w$.])(?:const|let|var)?\s*"
                r"([A-Za-z_$][\w$]*)\s*=(?!=)\s*"
                r"(?:async\s+)?(?:function\s*(\*)?\s*\([^)]*\)|"
                r"(?:\([^)]*\)|[A-Za-z_$][\w$]*)\s*=>)\s*",
                text):
            if _in_spans(m.start(), spans):
                continue
            name = m.group(1)
            uses = [u for u in re.finditer(
                r"\b" + re.escape(name) + r"\b", text)
                if not _in_spans(u.start(), spans)]
            iterated = bool(re.search(
                r"\b" + re.escape(name) +
                r"\s*\([^)]*\)\s*\.\s*next\s*\(|"
                r"\bfor\s*\([^)]*\bof\s+" + re.escape(name) +
                r"\b|yield\s*\*\s*" + re.escape(name) + r"\b|"
                r"\.\.\.\s*" + re.escape(name) + r"\s*\(",
                text))
            if len(uses) <= 1 or (m.group(2) and not iterated):
                blank(m.start(), stmt_end(m.end()))
            else:
                # Assigned, then nulled or replaced before any
                # call (redteam 9A W5): let f = () => fetch(...);
                # f = null; f() runs no fetch, and the body in
                # the text binds nothing. A call before the
                # reassignment stays live.
                reassign = re.search(
                    r"\b" + re.escape(name) +
                    r"\s*=(?!=)\s*(?:null|undefined|false|0n?|"
                    r"\(\s*\)\s*=>|function\b)",
                    text[m.end():])
                if reassign:
                    between = text[m.end():m.end()
                                   + reassign.start()]
                    if not re.search(
                            r"\b" + re.escape(name) + r"\s*\(",
                            between):
                        blank(m.start(), stmt_end(m.end()))
        # switch with a constant discriminant, no matching case
        # and no default never enters its block (U5):
        # switch(false) { case true: fetch(...) } binds nothing.
        for m in re.finditer(r"\bswitch\s*\(", text):
            if _in_spans(m.start(), spans):
                continue
            open_idx = text.index("(", m.start())
            close = paren_end(open_idx)
            # Compare by literal value, not truthiness (W5):
            # switch(1) case 2 and switch('a') case 'b' never
            # enter. A non-literal discriminant or case keeps
            # the older truthiness reading.
            value = _literal_value(text[open_idx + 1:close - 1],
                                   env_at(m.start()), declared_at(m.start()))
            truthy = _const_value(text[open_idx + 1:close - 1],
                                  env_at(m.start()),
                                  declared_at(m.start()))
            if value is None and truthy is None:
                continue
            body_start = close
            while body_start < len(text) and \
                    text[body_start] in " \t\n":
                body_start += 1
            if body_start >= len(text) or text[body_start] != "{":
                continue
            body_end = stmt_end(body_start)
            body = text[body_start:body_end]
            if re.search(r"\bdefault\s*:", body):
                continue
            case_texts = re.findall(r"\bcase\s+([^:]+):", body)
            if value is not None and case_texts and all(
                    _literal_value(c, env_at(m.start()), declared_at(m.start()))
                    is not None for c in case_texts):
                if value not in [_literal_value(c, env_at(m.start()), declared_at(m.start()))
                                 for c in case_texts]:
                    blank(m.start(), body_end)
                continue
            cases = [_const_value(c, env_at(m.start()), declared_at(m.start()))
                     for c in case_texts]
            if truthy not in cases:
                blank(m.start(), body_end)
        # An object or class method never called (U5):
        # const o = { m() { fetch(...) } } and class C { m() {
        # fetch(...) } } run nothing until o.m() or new C().m().
        for m in re.finditer(
                r"(?<![\w$.])(?:static\s+)?"
                r"(?:async\s+|\*\s*|get\s+|set\s+)?#?"
                r"([A-Za-z_$][\w$]*)\s*"
                r"(?:\([^)]*\)\s*\{|"
                r":\s*(?:async\s+)?(?:function\s*\*?\s*"
                r"\([^)]*\)|\([^)]*\)\s*=>)\s*\{)",
                text):
            if _in_spans(m.start(), spans):
                continue
            name = m.group(1)
            if name in ("if", "for", "while", "switch", "catch",
                        "function", "return", "else", "do", "new",
                        "typeof", "constructor", "static"):
                continue
            before = text[:m.start()].rstrip()
            if not before or before[-1] not in "{,;":
                # Class methods stand after a brace, semicolon or
                # the previous method closing brace, on their own
                # line; a plain call foo() { } is not a method.
                prev_line = before.rsplit("\n", 1)[-1].strip()
                if prev_line and not prev_line.endswith(("}", "{")):
                    continue
                if "class" not in text[:m.start()] and \
                        "{" not in before[-80:]:
                    continue
            if re.search(r"\.\s*" + re.escape(name) + r"\s*\(",
                         text):
                continue
            brace = text.index("{", m.start(), m.end())
            blank(m.start(), stmt_end(brace))
        # Statements after return or throw in the same block. A
        # conditional return (if (x) return; live code) and a case
        # label return do not kill what follows the block or arm.
        for m in re.finditer(r"\b(return|throw|break|continue)\b",
                             text):
            if _in_spans(m.start(), spans):
                continue
            before = text[:m.start()].rstrip()
            if before.endswith((")", ":", "?", "else", "do")):
                continue
            end = stmt_end(m.start())
            depth = 0
            for k in range(m.start()):
                if not _in_spans(k, spans):
                    if text[k] == "{":
                        depth += 1
                    elif text[k] == "}":
                        depth -= 1
            if depth <= 0:
                blank(end, len(text))
                continue
            j, cur = end, depth
            while j < len(text):
                if not _in_spans(j, spans):
                    if text[j] == "{":
                        cur += 1
                    elif text[j] == "}":
                        cur -= 1
                        if cur < depth:
                            break
                    elif cur == depth and re.match(
                            r"(?:case|default)\b", text[j:]):
                        break
                j += 1
            blank(end, j)
        new_text = "".join(chars)
        if new_text == text:
            break
        text = new_text
    return text


class _SyntheticMatch:
    """Match-shaped span for a network call found by evaluation,
    such as window[String.fromCharCode(...)](...) spelling fetch."""
    def __init__(self, start, end, group):
        self._start, self._end, self._group = start, end, group

    def start(self):
        return self._start

    def end(self):
        return self._end

    def group(self, index=0):
        return self._group


def _call_arguments(live, open_idx, spans):
    """Top-level argument strings of the call opening at open_idx."""
    args, depth, start, j = [], 0, open_idx + 1, open_idx
    while j < len(live):
        if not _in_spans(j, spans):
            ch = live[j]
            if ch in "([{":
                depth += 1
            elif ch in ")]}":
                depth -= 1
                if depth == 0:
                    args.append(live[start:j])
                    return [a for a in args if a.strip() or len(args) > 1]
            elif ch == "," and depth == 1:
                args.append(live[start:j])
                start = j + 1
        j += 1
    args.append(live[start:])
    return args


def _eval_js_value(expr, env):
    """(known, value) of a JS expression in env (redteam 10A W6):
    literals, concatenation, template literals, variables, object
    and array literals, a property or element of them, new URL
    with a base, new Request, decodeURIComponent, atob, a named
    function returning a value and kin. Anything else is unknown
    and names no destination; the evaluator is a finite textual
    scan, not a JS engine."""
    expr = str(expr or "").strip().rstrip(",")
    while expr.startswith("(") and expr.endswith(")") \
            and len(expr) > 1:
        inner = expr[1:-1]
        depth, quote, balanced = 0, None, True
        for ch in inner:
            if quote:
                if ch == quote:
                    quote = None
                continue
            if ch in "'\"`":
                quote = ch
            elif ch in "([{":
                depth += 1
            elif ch in ")]}":
                depth -= 1
                if depth < 0:
                    balanced = False
                    break
        if not balanced or depth != 0:
            break
        expr = inner.strip()
    # Arrow function value: const getUrl = () => address.
    arrow = re.match(
        r"(?:async\s+)?(?:\(([^)]*)\)|([A-Za-z_$][\w$]*))\s*=>\s*"
        r"(.+)$", expr, re.S)
    if arrow:
        params = [p.strip() for p in
                  (arrow.group(1) or arrow.group(2) or "").split(",")
                  if p.strip()]
        body = arrow.group(3).strip()
        if body.startswith("{"):
            ret = re.search(r"\breturn\s+([^;]+);?", body)
            body = ret.group(1) if ret else ""
        return True, ("function-return", params, body, dict(env))
    func = re.match(
        r"(?:async\s+)?function\s*(?:[A-Za-z_$][\w$]*)?\s*"
        r"\(([^)]*)\)\s*\{(.*)\}\s*$", expr, re.S)
    if func:
        params = [p.strip() for p in func.group(1).split(",")
                  if p.strip()]
        ret = re.search(r"\breturn\s+([^;]+);?", func.group(2))
        return True, ("function-return", params,
                      ret.group(1) if ret else "", dict(env))
    # A call of a named function returning the address.
    call = re.fullmatch(r"([A-Za-z_$][\w$]*)\s*\((.*)\)", expr, re.S)
    if call and isinstance(env.get(call.group(1)), tuple) and \
            env[call.group(1)] and \
            env[call.group(1)][0] == "function-return":
        _tag, params, body, captured = env[call.group(1)]
        local = dict(captured)
        local.update(env)
        arg_text = call.group(2).strip()
        args = []
        if arg_text:
            spans = _js_string_spans("(" + arg_text + ")")
            args = _call_arguments("(" + arg_text + ")", 0, spans)
        for param, arg in zip(params, args):
            known, value = _eval_js_value(arg, env)
            if known:
                local[param] = value
        return _eval_js_value(body, local)
    # Template literal with interpolations that evaluate.
    if len(expr) >= 2 and expr[0] == "`" and expr[-1] == "`":
        failed = []

        def interp(match):
            known, value = _eval_js_value(match.group(1), env)
            if not known:
                failed.append(match.group(1))
                return ""
            return _js_to_string(value)

        body = re.sub(r"\$\{([^}]*)\}", interp, expr[1:-1])
        if failed:
            return False, None
        return True, re.sub(r"\\(.)", r"\1", body)
    known, value = _const_expr(expr, env)
    if known:
        return True, value
    # Concatenation of parts that each evaluate, a function call
    # among them: fetch(getBase() + '/source').
    parts, depth, quote, start, i = [], 0, None, 0, 0
    while i < len(expr):
        ch = expr[i]
        if quote:
            if ch == "\\":
                i += 2
                continue
            if ch == quote:
                quote = None
        elif ch in "'\"`":
            quote = ch
        elif ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth -= 1
        elif ch == "+" and depth == 0:
            parts.append(expr[start:i])
            start = i + 1
        i += 1
    parts.append(expr[start:])
    if len(parts) > 1:
        values = [_eval_js_value(part, env) for part in parts]
        if all(item[0] for item in values):
            if any(isinstance(item[1], str) for item in values):
                return True, "".join(_js_to_string(item[1])
                                     for item in values)
            return True, sum(_js_to_number(item[1])
                             for item in values)
    return False, None


def _eval_js_string_expr(expr, env):
    """String value of a JS expression, or None (redteam 9A W6,
    10A W6): fetch(u), fetch of a concatenation, a Request or URL
    in a variable, u.href, u.toString(), an object property, an
    array element through a variable, a named function returning
    the address, decodeURIComponent, atob and a destructured
    variable name the address they evaluate to. Anything else
    evaluates to None and names no destination."""
    known, value = _eval_js_value(expr, env)
    if known and isinstance(value, str):
        return value
    return None


def _js_env(live, spans):
    """(position, name, value) assignments in order, so a
    destination can resolve the variable standing at the call
    (W6). Values are structured: a string, an object, an array, a
    function returning a value, or None when the right side does
    not evaluate, so a reassignment to an unknown value clears
    the earlier literal. Destructuring and a property assignment
    bind the names they name."""
    events = []

    def rhs_end(start):
        depth, j = 0, start
        while j < len(live):
            if not _in_spans(j, spans):
                ch = live[j]
                if ch in "([{":
                    depth += 1
                elif ch in ")]}":
                    if depth == 0:
                        return j
                    depth -= 1
                elif depth == 0 and ch in ";\n,":
                    return j
            j += 1
        return j

    for m in re.finditer(
            r"(?<![\w$.])(?:async\s+)?function\s+"
            r"([A-Za-z_$][\w$]*)\s*\(([^)]*)\)\s*\{", live):
        if _in_spans(m.start(), spans):
            continue
        depth, j = 1, m.end()
        while j < len(live) and depth:
            if not _in_spans(j, spans):
                if live[j] == "{":
                    depth += 1
                elif live[j] == "}":
                    depth -= 1
            j += 1
        body = live[m.end():j - 1]
        ret = re.search(r"\breturn\s+([^;]+);?", body)
        params = [p.strip() for p in m.group(2).split(",")
                  if p.strip()]
        events.append((m.start(), "assign", m.group(1),
                       ("function-return", params,
                        ret.group(1) if ret else "", {})))
    for m in re.finditer(
            r"(?<![\w$.])(?:const|let|var)\s+"
            r"(\[[^\]]*\]|\{[^}]*\})\s*=(?![=>])\s*", live):
        if _in_spans(m.start(), spans):
            continue
        events.append((m.start(), "destructure", m.group(1),
                       live[m.end():rhs_end(m.end())]))
    for m in re.finditer(
            r"(?<![\w$.])(?:const|let|var)?\s*"
            r"([A-Za-z_$][\w$]*)\s*=(?![=>])\s*", live):
        if _in_spans(m.start(), spans):
            continue
        if m.group(1) in ("const", "let", "var"):
            continue
        events.append((m.start(), "assign", m.group(1),
                       live[m.end():rhs_end(m.end())]))
    for m in re.finditer(
            r"(?<![\w$.])([A-Za-z_$][\w$]*)\s*"
            r"(?:\.\s*([A-Za-z_$][\w$]*)|\[\s*([^\]]+)\])\s*"
            r"=(?![=>])\s*", live):
        if _in_spans(m.start(), spans):
            continue
        key = m.group(2)
        if key is None:
            known, value = _const_expr(m.group(3), {})
            key = _js_to_string(value) if known else None
        if key is not None:
            events.append((m.start(), "member", (m.group(1), key),
                           live[m.end():rhs_end(m.end())]))
    events.sort(key=lambda item: item[0])
    out, env = [], {}
    for pos, kind, name, payload in events:
        if kind == "assign" and isinstance(payload, tuple):
            value = payload
            env[name] = value
            out.append((pos, name, value))
        elif kind == "assign":
            known, value = _eval_js_value(payload, env)
            env[name] = value if known else None
            out.append((pos, name, env[name]))
        elif kind == "member":
            base_name, key = name
            base = env.get(base_name)
            known, value = _eval_js_value(payload, env)
            if isinstance(base, dict):
                updated = dict(base)
                updated[key] = value if known else None
            elif isinstance(base, list) and key.isdigit():
                updated = list(base)
                idx = int(key)
                while len(updated) <= idx:
                    updated.append(_UNDEF)
                updated[idx] = value if known else None
            else:
                continue
            env[base_name] = updated
            out.append((pos, base_name, updated))
        else:
            known, value = _eval_js_value(payload, env)
            pattern = name.strip()
            if pattern.startswith("["):
                names = [part.strip().split("=")[0].strip()
                         for part in pattern[1:-1].split(",")]
                for idx, var in enumerate(names):
                    if not re.fullmatch(r"[A-Za-z_$][\w$]*", var):
                        continue
                    item = value[idx] if known and \
                        isinstance(value, list) and \
                        idx < len(value) else None
                    env[var] = item
                    out.append((pos, var, item))
            else:
                for part in pattern[1:-1].split(","):
                    part = part.strip()
                    if not part:
                        continue
                    if ":" in part:
                        key, var = [piece.strip() for piece
                                    in part.split(":", 1)]
                    else:
                        key = var = part
                    var = var.split("=")[0].strip()
                    key = key.strip("'\"")
                    if not re.fullmatch(r"[A-Za-z_$][\w$]*", var):
                        continue
                    item = value.get(key) if known and \
                        isinstance(value, dict) else None
                    env[var] = item
                    out.append((pos, var, item))
    return out



def _destination_for_match(live, match, spans, env_list=()):
    """Destination URL of one network call, from its destination
    argument only (redteam 7A T5): fetch(u, {headers: {referer:
    expected}}) and fetch(u) || 'expected' name no destination,
    however expected the header or the string beside the call is.
    fetch.call and bind take the destination as second argument,
    apply and Reflect.apply in the argument array, setAttribute,
    insertAdjacentHTML, setProperty and XHR open as second
    argument, and an assignment only when its right side starts
    with the string or url(...) that carries the resource."""
    head = match.group(0)
    low = head.lower()
    env = {}
    for pos, name, value in env_list:
        if pos < match.start():
            env[name] = value
    if re.search(r"(?:click|submit|requestsubmit)\s*\($", low):
        return None
    if "(" not in head and "=" in head or re.search(
            r"(?:srcset|src|href|action|poster|formaction|data|"
            r"background|ping|cite|manifest|srcdoc|textcontent|"
            r"content|httpequiv|baseval|"
            r"innerhtml|outerhtml|csstext|location(?:\.href)?|"
            r"\.style(?:\.\w+)?)\s*\+?=$", low.strip()):
        j = match.end()
        while j < len(live):
            if not _in_spans(j, spans) and live[j] in ";\n":
                break
            j += 1
        rhs = live[match.end():j].strip()
        # A variable or a concatenation on the right side names
        # the same destination as the literal it evaluates to
        # (W6); an unknown name names none.
        value = _eval_js_string_expr(rhs, env)
        if value is not None:
            if value.strip().startswith("//"):
                return "https:" + value.strip()
            found = _URL_IN_TEXT.search(value)
            return found.group(0).rstrip(".,;") if found else None
        if rhs[:1] in ("'", '"', "`") or rhs.lower().startswith("url("):
            found = _URL_IN_TEXT.search(rhs)
            return found.group(0).rstrip(".,;") if found else None
        return None
    if head.lstrip().startswith("<") or \
            re.match(r"import\s", low):
        j = match.start()
        seg = re.split(r";|\n", live[j:], maxsplit=1)[0]
        found = _URL_IN_TEXT.search(seg)
        return found.group(0).rstrip(".,;") if found else None
    if "(" in head:
        open_idx = match.start() + head.rfind("(")
    else:
        open_idx = None
        j = match.end()
        while j < len(live):
            if not _in_spans(j, spans):
                if live[j] == "(":
                    open_idx = j
                    break
                if live[j] in ";\n":
                    break
            j += 1
        if open_idx is None:
            return None
    args = _call_arguments(live, open_idx, spans)
    if not args:
        return None
    if "reflect" in low and "apply" in low:
        chosen = args[2] if len(args) > 2 else " ".join(args)
    elif "setattributens" in low.replace(" ", ""):
        # setAttributeNS(namespace, 'href', url): third argument.
        chosen = args[2] if len(args) > 2 else ""
    elif re.search(r"\.open\s*\(", low) and args and re.match(
            r"\s*['\"](?:GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS)"
            r"['\"]", args[0], re.I):
        # XHR open(method, url): the destination is the second
        # argument. window.open(url) carries it first (W6), and
        # reading the second argument there named no destination.
        chosen = args[1] if len(args) > 1 else ""
    elif re.search(r"\.(?:call|bind|apply)\s*\($", low) or \
            "setattribute" in low or "insertadjacenthtml" in low or \
            "setproperty" in low:
        chosen = args[1] if len(args) > 1 else ""
    elif re.search(r"\b(?:eval|function|settimeout|setinterval)\s*\($",
                   low) or "document.write" in low or \
            "insertrule" in low or "fontface" in low.replace(" ", "") or \
            "createelement" in low.replace(" ", ""):
        chosen = " ".join(args)
    else:
        chosen = args[0]
    # Evaluate first (W6): a concatenation names the joined
    # address, not its first literal piece, and a variable or
    # a Request in a variable names the address it was built
    # from. The textual search stays for forms that do not
    # evaluate, an axios config object among them.
    value = _eval_js_string_expr(chosen, env)
    if value is not None:
        if value.strip().startswith("//"):
            return "https:" + value.strip()
        found = _URL_IN_TEXT.search(value)
        return found.group(0).rstrip(".,;") if found else None
    found = _URL_IN_TEXT.search(chosen)
    return found.group(0).rstrip(".,;") if found else None


def _decoded_payloads(text):
    """Decoded texts of one JS argument (redteam 10A W4): string
    literal bodies, atob base64, percent decoding, character
    codes and hex or unicode escapes, recursed so a payload
    encoded twice still decodes. A finite decoder list, named:
    an encoding outside it decodes to nothing here."""
    out, seen = [], set()

    def add(value):
        if value and value not in seen and len(out) < 24:
            seen.add(value)
            out.append(value)

    def decode_layer(code):
        add(code)
        for m in re.finditer(r"atob\s*\(\s*['\"`]([A-Za-z0-9+/=\s]+)"
                             r"['\"`]\s*\)", code):
            try:
                add(base64.b64decode(
                    re.sub(r"\s+", "", m.group(1)),
                    validate=True).decode("utf-8", "replace"))
            except (binascii.Error, ValueError):
                pass
        for m in re.finditer(
                r"(?:decodeURIComponent|decodeURI|unescape)\s*\("
                r"\s*['\"`]([^'\"`]*)['\"`]\s*\)", code):
            try:
                import urllib.parse
                add(urllib.parse.unquote(m.group(1)))
            except Exception:
                pass
        for m in re.finditer(
                r"String\.(?:fromCharCode|fromCodePoint)\s*\(([^)]*)\)", code):
            try:
                add("".join(chr(int(n.strip(), 0))
                            for n in m.group(1).split(",")
                            if n.strip()))
            except (ValueError, OverflowError):
                pass
        bodies = [m.group(2) for m in re.finditer(
            r"(['\"`])((?:\\.|(?!\1).)*)\1", code, re.S)]
        if bodies:
            joined = "".join(bodies)
            add(joined)
            add(re.sub(r"\\x([0-9a-fA-F]{2})",
                       lambda m: chr(int(m.group(1), 16)), joined))
            add(re.sub(r"\\u\{?([0-9a-fA-F]{4,6})\}?",
                       lambda m: chr(int(m.group(1), 16)), joined))
            try:
                import urllib.parse
                add(urllib.parse.unquote(joined))
            except Exception:
                pass
            compact = re.sub(r"\s+", "", joined)
            if re.fullmatch(r"[A-Za-z0-9+/=]{8,}", compact):
                try:
                    add(base64.b64decode(
                        compact, validate=True).decode(
                            "utf-8", "replace"))
                except (binascii.Error, ValueError):
                    pass

    decode_layer(str(text or ""))
    for _ in range(3):
        before = len(out)
        for value in list(out):
            decode_layer(value)
        if len(out) == before:
            break
    return out


def _decoded_network_calls(live, spans):
    """(destination, position) of an eval, Function, timer or
    importScripts call whose payload decodes to a network call
    (redteam 10A W4): eval(atob(...)) spelling fetch of an evil
    address is that fetch, however the address is encoded. A
    payload decoding to plain code or text names no call."""
    out = []
    env = {}
    for pos, name, value in _js_env(live, spans):
        env[name] = value
    for m in re.finditer(
            r"\b(?:eval|Function|setTimeout|setInterval|"
            r"importScripts)\s*\(", live):
        if _in_spans(m.start(), spans):
            continue
        args = _call_arguments(live, m.end() - 1, spans)
        for arg in args[:1]:
            texts = [arg]
            value = _eval_js_string_expr(arg, env)
            if isinstance(value, str):
                texts.append(value)
            for text in texts:
                for decoded in [text] + _decoded_payloads(text):
                    if _BROWSER_NETWORK.search(decoded) or \
                            _URL_IN_TEXT.search(decoded):
                        found = _URL_IN_TEXT.search(decoded)
                        out.append((
                            found.group(0).rstrip(".,;")
                            if found else None, m.start()))
                        break
                else:
                    continue
                break
    return out


def _decoded_payloads(text):
    """Strings an encoded payload decodes to (redteam 10A W4):
    base64 through atob, percent-encoding through
    decodeURIComponent or unescape, character codes through
    String.fromCharCode and hex or unicode escapes in a string,
    decoded in layers. The decoder list stays finite: an
    encoding outside it is a named boundary of the textual scan.
    """
    out = []
    queue = [str(text or "")]
    for _layer in range(3):
        nxt = []
        for item in queue:
            for m in re.finditer(
                    r"\batob\s*\(\s*['\"`]([A-Za-z0-9+/=\s]+)"
                    r"['\"`]\s*\)", item):
                try:
                    decoded = base64.b64decode(
                        re.sub(r"\s+", "", m.group(1)),
                        validate=True).decode("utf-8", "replace")
                except (binascii.Error, ValueError):
                    continue
                out.append(decoded)
                nxt.append(decoded)
            for m in re.finditer(
                    r"\b(?:decodeURIComponent|decodeURI|unescape)"
                    r"\s*\(\s*['\"`]([^'\"`]+)['\"`]\s*\)",
                    item):
                import urllib.parse
                decoded = urllib.parse.unquote(m.group(1))
                if decoded != m.group(1):
                    out.append(decoded)
                    nxt.append(decoded)
            for m in re.finditer(
                    r"\.decode\s*\(\s*(?:new\s+)?"
                    r"(?:Uint8Array|Uint8ClampedArray|Int8Array)"
                    r"(?:\.from)?\s*\(\s*\[([0-9a-fA-Fx,\s]+)\]",
                    item):
                try:
                    decoded = bytes(
                        int(num.strip(), 0) & 0xFF
                        for num in m.group(1).split(",")
                        if num.strip()).decode("utf-8", "replace")
                except (ValueError, OverflowError):
                    continue
                out.append(decoded)
                nxt.append(decoded)
            for m in re.finditer(
                    r"Buffer\.from\s*\(\s*\[([0-9a-fA-Fx,\s]+)\]",
                    item):
                try:
                    decoded = bytes(
                        int(num.strip(), 0) & 0xFF
                        for num in m.group(1).split(",")
                        if num.strip()).decode("utf-8", "replace")
                except (ValueError, OverflowError):
                    continue
                out.append(decoded)
                nxt.append(decoded)
            for m in re.finditer(
                    r"Buffer\.from\s*\(\s*['\"`]([A-Za-z0-9+/=\s]+)"
                    r"['\"`]\s*,\s*['\"`](?:base64|base64url)"
                    r"['\"`]\s*\)",
                    item):
                try:
                    decoded = base64.b64decode(
                        re.sub(r"\s+", "", m.group(1)),
                        validate=True).decode("utf-8", "replace")
                except (binascii.Error, ValueError):
                    continue
                out.append(decoded)
                nxt.append(decoded)
            for m in re.finditer(
                    r"Buffer\.from\s*\(\s*['\"`]([0-9a-fA-F]+)"
                    r"['\"`](?:\s*,\s*['\"`]hex['\"`])?\s*\)",
                    item):
                # Only a hex-labelled form decodes as hex; a
                # bare digit string is text, not bytes.
                if "hex" not in m.group(0):
                    continue
                try:
                    decoded = bytes.fromhex(
                        m.group(1)).decode("utf-8", "replace")
                except ValueError:
                    continue
                out.append(decoded)
                nxt.append(decoded)
            for m in re.finditer(
                    r"\[([0-9a-fA-Fx,\s]+)\]\s*\.\s*map\s*\(\s*"
                    r"(?:\(\s*)?([A-Za-z_$][\w$]*)\s*(?:\)\s*)?"
                    r"=>\s*String\.(?:fromCharCode|fromCodePoint)"
                    r"\s*\(\s*\2\s*\)\s*\)",
                    item):
                try:
                    decoded = "".join(
                        chr(int(num.strip(), 0))
                        for num in m.group(1).split(",")
                        if num.strip())
                except (ValueError, OverflowError):
                    continue
                out.append(decoded)
                nxt.append(decoded)
            for m in re.finditer(
                    r"\[([0-9a-fA-Fx,\s]+)\]\s*\.\s*map\s*\(\s*"
                    r"String\.(?:fromCharCode|fromCodePoint)\s*\)",
                    item):
                try:
                    decoded = "".join(
                        chr(int(num.strip(), 0))
                        for num in m.group(1).split(",")
                        if num.strip())
                except (ValueError, OverflowError):
                    continue
                out.append(decoded)
                nxt.append(decoded)
            for m in re.finditer(
                    r"String\.(?:fromCharCode|fromCodePoint)\s*\(([0-9a-fA-Fx,\s]+)\)",
                    item):
                try:
                    decoded = "".join(
                        chr(int(num.strip(), 0)) for num in
                        m.group(1).split(",") if num.strip())
                except (ValueError, OverflowError):
                    continue
                out.append(decoded)
                nxt.append(decoded)
            for m in re.finditer(
                    r"String\.(?:fromCharCode|fromCodePoint)"
                    r"\s*\(\s*\.\.\.\s*"
                    r"\[([0-9a-fA-Fx,\s]+)\]\s*\)", item):
                # A spread byte array (redteam 17 class 1):
                # String.fromCharCode(...[102, 101, ...])
                # decodes the same bytes the plain call does.
                try:
                    decoded = "".join(
                        chr(int(num.strip(), 0)) for num in
                        m.group(1).split(",") if num.strip())
                except (ValueError, OverflowError):
                    continue
                out.append(decoded)
                nxt.append(decoded)
            for m in re.finditer(
                    r"(['\"`])((?:(?!\1).)*)\1\s*\.\s*split"
                    r"\s*\(\s*(['\"`])\3\s*\)\s*\.\s*"
                    r"(?:reverse|toReversed)\s*\(\s*\)\s*"
                    r"\.\s*join\s*\(\s*(['\"`])\4\s*\)",
                    item):
                # A reversed string (redteam 17 class 1):
                # '...'.split('').reverse().join('') is the
                # string read backwards, however eval wraps it.
                decoded = m.group(2)[::-1]
                out.append(decoded)
                nxt.append(decoded)
            for m in re.finditer(
                    r"\[\s*\.\.\.\s*(['\"`])"
                    r"((?:(?!\1).)*)\1\s*\]\s*\.\s*"
                    r"(?:reverse|toReversed)\s*\(\s*\)\s*"
                    r"\.\s*join\s*\(\s*(['\"`])\3\s*\)",
                    item):
                decoded = m.group(2)[::-1]
                out.append(decoded)
                nxt.append(decoded)
            for m in re.finditer(r"['\"`]([^'\"`]*"
                                 r"(?:\\x[0-9a-fA-F]{2}|"
                                 r"\\u[0-9a-fA-F]{4})[^'\"`]*)"
                                 r"['\"`]", item):
                decoded = re.sub(
                    r"\\x([0-9a-fA-F]{2})",
                    lambda mm: chr(int(mm.group(1), 16)),
                    m.group(1))
                decoded = re.sub(
                    r"\\u([0-9a-fA-F]{4})",
                    lambda mm: chr(int(mm.group(1), 16)), decoded)
                out.append(decoded)
                nxt.append(decoded)
            # A bare base64 string handed to eval or Function is
            # decoded by the code around it in the named forms;
            # a long base64 literal that decodes to a network
            # call is that call in encoding, not a mention.
            for m in re.finditer(
                    r"['\"`]([A-Za-z0-9+/]{24,}={0,2})['\"`]",
                    item):
                try:
                    decoded = base64.b64decode(
                        m.group(1), validate=True).decode(
                        "utf-8", "replace")
                except (binascii.Error, ValueError):
                    continue
                if _BROWSER_NETWORK.search(decoded) or \
                        _URL_IN_TEXT.search(decoded):
                    out.append(decoded)
                    nxt.append(decoded)
        queue = nxt
        if not queue:
            break
    return out


def _browser_calls(target):
    """(destination, read_capable) of every live network call.

    Read-capable means the call can return the fragment or navigate
    to it: fetch, XHR, axios, dynamic import, WebSocket,
    EventSource, window.open, location, a meta refresh, an href
    assignment followed by a click and an action assignment
    followed by a submit. A sendBeacon, an Image src, an el.src, a
    link or anchor href assignment with no click, a form action
    assignment with no submit, a poster, background, ping, style
    url, FontFace, Audio or srcdoc load cannot return the fragment
    (redteam 8A U6), so it is a network call for classification,
    forbidden in LOCAL, but it binds nothing in EXTERNAL.
    Destination URL of every live network call in a target, in
    order.

    Each entry is the URL inside that call destination argument
    (redteam 7A T5), or None when the call carries a variable or a
    relative path. A URL in a header object, in a string beside the
    call or in any later argument is not the destination. A URL
    mentioned before the call, in a comment, in a string literal or
    in dead code is never a destination (redteam 5A O6, 6A Q6):
    binding by a mentioned URL let an expected address spelled
    after a fetch to another address pass as a bound read of the
    expected source. A fetch alias (const f = fetch; f(url)) is a
    network call under its alias name."""
    text = str(target or "")
    if re.match(r"\s*(?:echo|printf)\b", text, re.I):
        return []
    live = _js_live_text(text)
    spans = _js_string_spans(live)
    matches = [m for m in _BROWSER_NETWORK.finditer(live)
               if not _in_spans(m.start(), spans)]
    # Fetch under an alias: const f = fetch, f = fetch with no
    # declaration (T4), let f = window.fetch, const {fetch: f} =
    # window. The alias call is the network call.
    for alias in re.finditer(
            r"(?<![\w$.])(?:(?:const|let|var)\s+)?"
            r"([A-Za-z_$][\w$]*)\s*=(?!=)\s*"
            r"(?:window\.|globalThis\.|self\.)?fetch\b|"
            r"(?:\b(?:const|let|var)\s*)?\{\s*fetch\s*:\s*"
            r"([A-Za-z_$][\w$]*)\s*\}", live):
        if _in_spans(alias.start(), spans):
            continue
        name = alias.group(1) or alias.group(2)
        for call in re.finditer(r"\b" + re.escape(name) +
                                r"\s*(?:\?\.)?\s*\(", live):
            if call.start() > alias.end() and \
                    not _in_spans(call.start(), spans):
                matches.append(call)
    # Bracket name built by evaluation (T4): window[`fe` + `tch`]
    # and window[String.fromCharCode(102, 101, ...)] spell fetch
    # without writing it. The inner expression is evaluated from
    # its string pieces and character codes only; anything else in
    # it is not evaluated and names no call here.
    for bracket in re.finditer(
            r"\b(?:window|globalThis|self)\s*\[([^\]]+)\]\s*\(",
            live):
        if _in_spans(bracket.start(), spans):
            continue
        inner = bracket.group(1)
        if "fromcharcode" not in inner.lower() and \
                "fromcodepoint" not in inner.lower() and "`" not in inner \
                and "+" not in inner:
            continue
        pieces, rest, pos = [], inner, 0
        ok = True
        while pos < len(rest):
            piece = re.match(
                r"\s*(?:\+\s*)?(?:String\.(?:fromCharCode|fromCodePoint)\s*\(([^)]*)\)"
                r"|'([^']*)'|\"([^\"]*)\"|`([^`]*)`)", rest[pos:],
                re.I)
            if not piece:
                ok = rest[pos:].strip() in ("", "+")
                break
            if piece.group(1) is not None:
                try:
                    pieces.append("".join(
                        chr(int(num.strip(), 0))
                        for num in piece.group(1).split(",")
                        if num.strip()))
                except (ValueError, OverflowError):
                    ok = False
                    break
            else:
                literal = next(g for g in piece.groups()[1:]
                               if g is not None)
                literal = re.sub(
                    r"\$\{\s*(?:'([^']*)'|\"([^\"]*)\")\s*\}",
                    lambda m: m.group(1) or m.group(2) or "",
                    literal)
                pieces.append(literal)
            pos += piece.end()
        if ok and "".join(pieces) == "fetch":
            matches.append(_SyntheticMatch(
                bracket.start(), bracket.end(), bracket.group(0)))
    matches.sort(key=lambda m: m.start())
    # Encoded network code (W4): eval(atob(...)) spelling fetch
    # to another address is that fetch, however the target names
    # state.db beside it. The decoded payload is scanned for a
    # network call or a URL only when an evaluator or a decoder
    # stands in the live code; a base64 string merely mentioned
    # in a comment or a plain assignment opens nothing. The
    # destination is the URL inside the decoded call.
    decoded_calls = []
    if re.search(r"\b(?:eval|Function|setTimeout|setInterval|"
                 r"atob|decodeURIComponent|decodeURI|unescape|"
                 r"fromCharCode|fromCodePoint|TextDecoder)\b",
                 live):
        for payload in _decoded_payloads(live):
            if _BROWSER_NETWORK.search(payload) or \
                    _URL_IN_TEXT.search(payload):
                found = _URL_IN_TEXT.search(payload)
                decoded_calls.append(
                    (found.group(0).rstrip(".,;") if found
                     else None, "eval(", len(live)))
    destinations = []
    for match in matches:
        seg_end = match.start()
        while seg_end < len(live):
            if not _in_spans(seg_end, spans) and \
                    live[seg_end] in ";\n":
                break
            seg_end += 1
        segment = live[match.start():seg_end]
        head = match.group(0).lower()
        low = segment.lower()
        # Forms that fetch only when they name a resource: a plain
        # write or assignment of text, and eval of plain code, are
        # local probes, not network reads.
        if "document.write" in head and not (
                _URL_IN_TEXT.search(segment) or "script" in low
                or "src" in low):
            continue
        if ("innerhtml" in head or "outerhtml" in head
                or "insertadjacenthtml" in head) and not (
                _URL_IN_TEXT.search(segment)
                or re.search(r"<(?:img|script|iframe|link|a|form|"
                             r"source|video|audio)\b", low)
                or re.search(r"\b(?:src|href|action)\s*=", low)):
            continue
        if (".style" in head or "csstext" in head) and \
                "url(" not in low:
            continue
        if "insertrule" in head and "@import" not in low and \
                "url(" not in low:
            # insertRule of a plain style rule fetches nothing; an
            # @import rule fetches its stylesheet (T4).
            continue
        if re.match(r"(?:eval|function|settimeout|setinterval)\b",
                    head) and not re.search(
                r"\b(?:fetch|xmlhttprequest|websocket|eventsource|"
                r"sendbeacon|import\s*\(|importscripts)\b|https?://|"
                r"wss?://", low):
            continue
        if "createelement" in head.replace(" ", "") and not (
                _URL_IN_TEXT.search(live[match.start():])
                or re.search(r"\.(?:src|href)\s*=",
                             live[match.start():])):
            continue
        if re.search(r"new\s+image", head, re.I) and not re.search(
                r"\.src\s*=", live[match.start():]):
            # new Image() alone fetches nothing until src is set; the
            # src assignment, when present, is its own destination.
            continue
        # Round-8 forms that fetch only when they name a resource
        # (U4): a background colour, a textContent of plain text, a
        # srcdoc of plain text, a content assignment with no
        # refresh and a setAttribute style with no url fetch
        # nothing and stay local probes.
        if re.search(r"\.(?:background|ping|cite|manifest)\s*\+?=$",
                     head.strip()) and not (
                _URL_IN_TEXT.search(segment) or "url(" in low):
            continue
        if "textcontent" in head and "@import" not in low and \
                "url(" not in low:
            continue
        if "srcdoc" in head and not (
                _URL_IN_TEXT.search(segment)
                or re.search(r"<(?:img|script|iframe|link|a|form|"
                             r"source|video|audio)\b", low)
                or re.search(r"\b(?:src|href|action)\s*=", low)):
            continue
        if re.search(r"\.(?:content|httpequiv)\s*\+?=$",
                     head.strip()) and not (
                "refresh" in low or "url=" in low
                or _URL_IN_TEXT.search(segment)):
            continue
        if "setattribute" in head and "style" in segment.lower() \
                and "url(" not in low and \
                not _URL_IN_TEXT.search(segment):
            continue
        destinations.append(
            (_destination_for_match(live, match, spans,
                                    _js_env(live, spans)),
             head, match.start()))
    for dest, pos in _decoded_network_calls(live, spans):
        destinations.append((dest, "eval decoded", pos))
    destinations.sort(key=lambda item: item[2])
    # An href assignment followed by a click, and an action
    # assignment followed by a submit, navigate (U6 controls); the
    # same assignment alone binds nothing.
    destinations.extend(decoded_calls)
    heads = [head for _dest, head, _pos in destinations]
    has_click = any(re.search(r"\.\s*click\s*\($", h) for h in heads)
    has_submit = any(re.search(r"\.\s*(?:submit|requestsubmit)"
                               r"\s*\($", h) for h in heads)
    calls = []
    for dest, head, pos in destinations:
        write_only = bool(re.search(
            r"sendbeacon|new\s+image|new\s+audio|fontface|"
            r"\.(?:srcset|src|poster|background|ping|cite|manifest|"
            r"srcdoc|textcontent)\s*\+?=$|"
            r"\.href\s*\.\s*baseval\s*\+?=$|"
            r"setattribute|\.style|csstext|insertrule|innerhtml|"
            r"outerhtml|insertadjacenthtml|document\.write|"
            r"createelement", head.strip()))
        if re.search(r"\.href\s*\+?=$", head.strip()):
            write_only = not has_click
        if head.strip().startswith("location"):
            # location.href assigned directly navigates (W6);
            # it is not an anchor href waiting for a click.
            write_only = False
        if re.search(r"\.(?:action|formaction)\s*\+?=$",
                     head.strip()):
            write_only = not has_submit
        if write_only and re.search(
                r"\.(?:src|href)\s*\+?=$", head.strip()):
            # A resource element inserted into the document, or
            # an image decoded, loads its address (redteam 9A
            # W6): script src with append to head, iframe src
            # with append to body, link href with append to
            # head and img src with decode are honest reads.
            # The bare assignment alone still binds nothing
            # (U6), and an anchor href inserted into the page
            # navigates nowhere, so the element must be a
            # resource element by creation or by name.
            before = live[:pos]
            var = re.search(r"([A-Za-z_$][\w$]*)\s*$",
                            before.rstrip())
            name = var.group(1) if var else ""
            resource = bool(re.search(
                r"(?:script|iframe|frame|link|img|image|style)",
                name, re.I)) or bool(name and re.search(
                r"\b" + re.escape(name) +
                r"\s*=\s*(?:document\.)?createElement\s*\(\s*"
                r"['\"](?:script|iframe|link|img)['\"]", live)) \
                or bool(name and re.search(
                r"\b" + re.escape(name) +
                r"\s*=\s*new\s+Image\b", live))
            after = live[pos:]
            inserted = bool(re.search(
                r"\.\s*(?:appendChild|append|prepend|insertBefore|"
                r"replaceChildren|decode)\s*\(", after))
            if resource and inserted:
                write_only = False
        if re.search(r"\.\s*(?:click|submit|requestsubmit)\s*\($",
                     head.strip()):
            # The click or submit activates the assignment before
            # it; it carries no destination of its own.
            write_only = True
        calls.append((dest, not write_only))
    return calls


def _browser_destinations(target):
    return [dest for dest, _read in _browser_calls(target)]


def _browser_destination(target):
    """Destination URL a browser_exec target binds to, or None.

    The destination of the last live read-capable network call in
    the target, read from that call argument, or a bare URL
    target. An echoed or merely assigned URL has no destination,
    because nothing opened it, an expected URL mentioned before a
    fetch elsewhere binds nothing (O6), and a write-only call
    after a fetch elsewhere, a sendBeacon, an Image src, an
    el.src, a link or anchor href with no click or a form action
    with no submit, binds nothing either (U6): binding asks
    whether the last read could have returned the fragment.
    """
    text = str(target or "")
    if re.match(r"\s*(?:echo|printf)\b", text, re.I):
        return None
    calls = _browser_calls(text)
    if calls:
        reads = [dest for dest, read in calls if read]
        return reads[-1] if reads else None
    bare = _BROWSER_URL.match(text)
    if bare:
        return bare.group(1).rstrip(".,;")
    return None


_NETWORK_COMMANDS = {"curl", "wget", "aria2c", "axel",
                     # Redteam 7A T9 network tools beyond curl.
                     "lynx", "w3m", "links", "elinks", "http",
                     "https", "xh", "httpie", "curlie", "scp",
                     "sftp", "ftp", "telnet", "nc", "ncat",
                     "netcat", "socat", "rsync", "git", "openssl",
                     # Redteam 8A U8 network tools beyond curl.
                     "wget2", "yt-dlp", "youtube-dl", "ffmpeg",
                     "ffprobe", "chromium", "chromium-browser",
                     "google-chrome", "chrome", "headless_shell",
                     "svn", "duckdb", "aws", "gsutil", "azcopy",
                     # Redteam 9A W8 cloud, DNS and registry
                     # tools beyond curl.
                     "rclone", "s3cmd", "gcloud", "az", "deno",
                     "ipfs", "dig", "nslookup", "drill", "host",
                     "pip", "pip3", "gem",
                     # Redteam 10A W8 network tools beyond the
                     # round-9 list. The list stays finite; a
                     # tool outside it is a named boundary.
                     "gnutls-cli", "transmission-cli",
                     "transmission-remote", "mc", "b2", "kdig",
                     "dog", "doggo", "npm", "npx", "yarn", "pnpm",
                     "bun", "cargo", "go", "composer", "brew",
                     "apt", "apt-get", "dnf", "yum", "pacman",
                     "apk", "snap", "flatpak", "docker",
                     "podman", "nerdctl", "skopeo", "crane",
                     "oras", "singularity", "apptainer", "helm",
                     "ssh", "mosh", "finger", "whois",
                     "mosquitto_sub", "mosquitto_pub",
                     "redis-cli", "mongosh", "mongo", "psql",
                     "mysql", "mariadb", "ldapsearch",
                     "snmpwalk", "rpcinfo", "showmount", "conda",
                     "mamba", "uv", "poetry", "bundle", "kubectl",
                     "resolvectl", "getent",
                     # Redteam 11A klasa 5: tftp, ping,
                     # traceroute i hg clone czytaja siec.
                     "tftp", "ping", "ping6", "traceroute",
                     "traceroute6", "tracepath", "mtr", "hg",
                     # Redteam 13 klasa 5: grpcurl, nmap
                     # i iperf3 do zdalnego hosta czytaja siec.
                     "grpcurl", "nmap", "iperf3", "iperf",
                     # Redteam 14 class 5: kafka consumers
                     # and producers read a broker.
                     "kcat", "kafkacat",
                     "kafka-console-consumer",
                     "kafka-console-producer",
                     # Redteam 17 class 5: message, registry
                     # and secrets clients naming a remote
                     # server read the network.
                     "nats", "pulsar-client", "consul",
                     "etcdctl", "vault"}
_DESTRUCTIVE_COMMANDS = {"rm", "rmdir", "unlink", "shred", "truncate",
                         "dd", "mv"}
# Obvious HTTP client calls inside a local-exec target are network
# reads dressed as code, the terminal kin of browser fetch (Q8).
_HTTP_CLIENT = re.compile(
    r"\b(?:requests|httpx|aiohttp|urllib\.request|http\.client)\s*\."
    r"\s*(?:get|post|put|delete|head|request|urlopen|Client|"
    r"AsyncClient|Session|HTTPSConnection|HTTPConnection)\b|"
    r"\b(?:HTTPSConnection|HTTPConnection)\s*\(|"
    r"\brequire\s*\(\s*['\"]https?['\"]\s*\)\s*\.\s*"
    r"(?:get|request)\s*\(|"
    # Redteam 8A U8: php and R reading an https address by name.
    r"\bfile_get_contents\s*\(\s*['\"]https?://|"
    r"\breadLines\s*\(\s*['\"]https?://|"
    r"\bdownload\.file\s*\(\s*['\"]https?://|"
    r"\bcurl_init\s*\(\s*['\"]https?://|"
    r"\bfopen\s*\(\s*['\"]https?://|\burlopen\s*\(|"
    r"\bNet::HTTP\b|\bURI\.open\s*\(|\bfetch\s*\(\s*['\"]https?://|"
    # Redteam 7A T9: node https.get and kin in a terminal target.
    r"\bhttps?\s*\.\s*(?:get|request)\s*\(|"
    r"\bhttp2\s*\.\s*connect\s*\(|"
    r"\b(?:net|tls)\s*\.\s*connect\s*\(|"
    r"\baxios\s*(?:\(|\.)|\bgot\s*\(\s*['\"]https?://|"
    # Redteam 11A klasa 5: perl LWP i kin.
    r"LWP::(?:Simple|UserAgent)\b|HTTP::Tiny\b|"
    r"Mojo::UserAgent\b|WWW::Mechanize\b|"
    r"\bsocket\s*\.\s*(?:create_connection|socket)\s*\(",
    re.I)


def _split_shell_segments(text):
    """Shell segments split on ;, &&, ||, |, & and newline outside
    quotes (redteam 7A T8): a semicolon inside a quoted interpreter
    payload, python3 -c "import sys; sys.stdout.write(...)", is
    payload, not a command separator, and splitting there hid the
    print from the echo check."""
    text = str(text or "")
    parts, start, i, quote = [], 0, 0, None
    while i < len(text):
        ch = text[i]
        if quote:
            if ch == "\\" and quote == '"':
                i += 2
                continue
            if ch == quote:
                quote = None
            i += 1
            continue
        if ch in "'\"":
            quote = ch
            i += 1
            continue
        if text.startswith("&&", i) or text.startswith("||", i):
            parts.append(text[start:i])
            i += 2
            start = i
            continue
        if ch in ";|\n":
            parts.append(text[start:i])
            i += 1
            start = i
            continue
        if ch == "&" and not (i > 0 and text[i - 1] in "><") and \
                not (i + 1 < len(text) and text[i + 1] == ">"):
            parts.append(text[start:i])
            i += 1
            start = i
            continue
        i += 1
    parts.append(text[start:])
    return parts


def _segment_command(segment):
    """(command_word, remaining_tokens) of one shell segment, after
    stripping keywords, environment assignments and wrappers with
    their flags, or (None, []) when the segment names no command.
    A shell -c payload is judged as its own command, recursively.
    Only the command word counts, so grep curl state.db is grep."""
    seg = str(segment).replace("${IFS}", " ")
    try:
        tokens = shlex.split(seg)
    except ValueError:
        tokens = seg.split()
    for _ in range(16):
        while tokens and (tokens[0] in _SHELL_KEYWORDS
                          or _ENV_ASSIGN.match(tokens[0])):
            tokens = tokens[1:]
        if not tokens:
            return None, []
        word = _command_word(tokens[0])
        if word in ("sh", "bash", "zsh", "dash", "fish", "ksh", "ash",
                    "csh", "tcsh"):
            for j, tok in enumerate(tokens[1:], 1):
                if re.fullmatch(r"-\w*c\w*", tok) and \
                        j + 1 < len(tokens):
                    payload = tokens[j + 1]
                    for part in _split_shell_segments(payload):
                        found, rest = _segment_command(part)
                        if found:
                            return found, rest
                    return None, []
            return word, tokens[1:]
        if word == "eval":
            return _segment_command(" ".join(tokens[1:]))
        if word == "busybox":
            rest = [t for t in tokens[1:] if not t.startswith("-")]
            return _segment_command(" ".join(rest)) if rest \
                else (None, [])
        if word in _ECHO_WRAPPERS or word == "chronic":
            nxt = _consume_wrapper_flags(word, tokens, 1)
            if nxt is None:
                return None, []
            if isinstance(nxt, str):
                return _segment_command(nxt)
            tokens = tokens[nxt:]
            if word == "timeout" and tokens:
                tokens = tokens[1:]
            elif word in ("chroot", "flock") and len(tokens) >= 2:
                tokens = tokens[1:]
            continue
        return word, tokens[1:]
    return None, []


def _shell_commands(target):
    """(command_word, remaining_tokens, segment) per shell segment."""
    out = []
    for segment in _split_shell_segments(target):
        word, rest = _segment_command(segment)
        if word:
            out.append((word, rest, segment))
    return out


def _expanded_shell_commands(target, depth=0):
    """Shell commands with container, ssh, kubectl and shell
    payloads expanded (redteam 7A T9): docker run alpine curl
    https://evil and ssh localhost curl https://evil run curl,
    however the payload is wrapped. The top segment is kept too,
    so a destructive or network word at either level is seen."""
    out = _shell_commands(target)
    if depth > 4:
        return out
    for segment in _split_shell_segments(target):
        seg = str(segment).replace("${IFS}", " ")
        try:
            tokens = shlex.split(seg)
        except ValueError:
            tokens = seg.split()
        while tokens and (tokens[0] in _SHELL_KEYWORDS
                          or _ENV_ASSIGN.match(tokens[0])):
            tokens = tokens[1:]
        if not tokens:
            continue
        word, _rest = _segment_command(segment)
        # The payload wrapper is the raw command word when it is
        # one (bash -c 'grep x; curl evil' expands the whole
        # payload, not only its first command), else the word
        # behind a wrapper (sudo docker run ...).
        raw_word = _command_word(tokens[0])
        wrappers = _SHELLS | {"docker", "podman", "nerdctl", "ssh",
                              "mosh", "kubectl", "eval"}
        if raw_word in wrappers:
            word = raw_word
        start = next((j for j, tok in enumerate(tokens)
                      if _command_word(tok) == word), 0)
        inner = tokens[start:]
        payload = None
        if word in _SHELLS:
            for j, tok in enumerate(inner[1:], 1):
                if re.fullmatch(r"-\w*c\w*", tok) or \
                        tok.lower() in ("-command", "--command"):
                    if j + 1 < len(inner):
                        payload = inner[j + 1]
                    break
        elif word in ("docker", "podman", "nerdctl"):
            command = _container_payload(inner)
            if command:
                payload = " ".join(command)
        elif word in ("ssh", "mosh"):
            command = _ssh_payload(inner)
            if command:
                payload = command[0] if len(command) == 1 \
                    else " ".join(command)
        elif word == "kubectl" and len(inner) > 1 and \
                inner[1] == "exec":
            rest = inner[2:]
            while rest and rest[0].startswith("-"):
                rest = rest[2:] if rest[0] in (
                    "-c", "--container", "-n", "--namespace") \
                    else rest[1:]
            if rest:
                rest = rest[1:]  # pod name
            if rest and rest[0] == "--":
                rest = rest[1:]
            if rest:
                payload = " ".join(rest)
        elif word == "eval" and len(inner) > 1:
            payload = " ".join(inner[1:])
        if payload:
            out.extend(_expanded_shell_commands(payload, depth + 1))
    return out


def _token_url(tok):
    """URL a command token itself names, or None: a scheme URL, a
    --url= value, a scheme-less host, an IPv6 literal in brackets
    or a user@host:path remote. A header token naming a referer
    URL is not the destination, however expected it is (T5 kin)."""
    tok = str(tok).strip("'\"")
    if tok.lower().startswith("file://"):
        return None
    if tok.startswith("--url="):
        tok = tok[len("--url="):].strip("'\"")
    elif tok.startswith("-") and "=" in tok:
        return None
    if re.match(r"(?:https?|ftp|git|ssh|rsync)://", tok, re.I):
        return tok
    if re.match(r"\[[0-9a-fA-F:]+\](?::\d+)?(?:/\S*)?$", tok):
        return "https://" + tok
    if re.match(r"(?:[\w-]+\.)+[\w-]+(?::\d+)?(?:/\S*)?$", tok) \
            or re.match(r"localhost(?::\d+)?(?:/\S*)?$", tok):
        return "https://" + tok
    m = re.match(r"(?:[\w.-]+@)?((?:[\w-]+\.)+[\w-]+|localhost)"
                 r":(/\S*|\S+)$", tok)
    if m:
        path = m.group(2)
        return "https://" + m.group(1) + \
            (path if path.startswith("/") else "/" + path)
    return None


def _network_command_url(word, rest, segment):
    """URL a network segment fetches, or None when it fetches no
    network address: a file:// URL is a local read, and a bare
    --help or --version fetches nothing. Beyond curl and wget
    (redteam 7A T9): git clone, lynx, the http client command,
    scp, nc and openssl s_client fetch the network, while git
    log, a local scp and openssl enc stay local."""
    if word not in _NETWORK_COMMANDS:
        return None
    if word == "git":
        args, i = list(rest), 0
        while i < len(args) and args[i].startswith("-"):
            i += 2 if args[i] in ("-C", "-c", "--git-dir",
                                  "--work-tree") else 1
        if i >= len(args) or args[i] not in (
                "clone", "fetch", "pull", "ls-remote", "submodule",
                "archive"):
            return None
        if args[i] == "archive":
            # git archive HEAD is local; git archive with a
            # --remote reads the network (U8).
            for j, tok in enumerate(args[i + 1:], i + 1):
                if tok.startswith("--remote="):
                    remote = tok.split("=", 1)[1]
                    return _token_url(remote) or \
                        "https://git-remote.invalid/"
                if tok == "--remote" and j + 1 < len(args):
                    return _token_url(args[j + 1]) or \
                        "https://git-remote.invalid/"
            return None
        for tok in args[i + 1:]:
            if tok == "#":
                break
            url = _token_url(tok)
            # A dotted local path, git clone repo.git, is not a
            # host; a scheme, a slash or a host:path remote is.
            if url and ("://" in tok or "/" in tok or ":" in tok):
                return url
        # git fetch or pull of a named remote reads the network
        # even when the row names no URL to bind to.
        return "https://git-remote.invalid/"
    if word == "hg":
        args = [tok for tok in rest if tok != "#"]
        verbs = [tok for tok in args if not tok.startswith("-")]
        if not verbs or verbs[0] not in (
                "clone", "pull", "incoming", "outgoing"):
            return None
        for tok in args:
            url = _token_url(tok)
            if url and ("://" in tok or ":" in tok):
                return url
        if len(verbs) > 1 and not verbs[1].startswith(
                ("./", "../", "/", "~")):
            return "https://hg-remote.invalid/"
        return None
    if word in ("tftp", "ping", "ping6", "traceroute",
                "traceroute6", "tracepath", "mtr"):
        # Host zdalny to odczyt sieci; localhost zostaje
        # lokalny (redteam 11A klasa 5).
        skip_next = False
        for tok in rest:
            if tok == "#":
                break
            if skip_next:
                skip_next = False
                continue
            if tok in ("-c", "-I", "-w", "-W", "-s", "-i",
                       "-m", "-q", "-p", "-t", "-l", "-b"):
                skip_next = True
                continue
            if tok.startswith("-") or tok.isdigit():
                continue
            host = tok.rsplit("@", 1)[-1].split(":")[0] \
                .split("/")[0].strip("'\"[]")
            if host in ("localhost", "127.0.0.1", "::1"):
                return None
            if host:
                return "https://" + host + "/"
        return None
    if word in ("grpcurl", "nmap", "iperf3", "iperf"):
        # Remote host is a network read, localhost and a bare
        # --help or --version stay local (redteam 13 class 5).
        args = []
        for tok in rest:
            if tok == "#":
                break
            args.append(tok.strip("'\""))
        if any(tok in ("--help", "-h", "--version", "-V",
                       "version") for tok in args):
            return None
        arg_flags = {
            "grpcurl": {"-d", "--data", "-H", "--rpc-header",
                        "-import-path", "-proto", "-protoset",
                        "-authority", "-connect-timeout",
                        "-max-time", "-max-msg-sz", "-cacert",
                        "-cert", "-key", "-servername", "-format",
                        "-emit-defaults", "-user-agent"},
            "nmap": {"-p", "--top-ports", "-oN", "-oX", "-oG",
                     "-oA", "-oS", "--script", "--script-args",
                     "-iL", "--exclude", "--excludefile", "-e",
                     "--source-port", "--data-length", "-T",
                     "--min-rate", "--max-rate", "--host-timeout",
                     "--scan-delay", "--max-retries", "-g",
                     "--source-port", "-D", "-S", "--spoof-mac",
                     "--ttl", "--badsum", "-b", "--proxies",
                     "--dns-servers", "--system-dns"},
            "iperf3": {"-p", "--port", "-t", "--time",
                       "-b", "--bandwidth", "-P", "--parallel",
                       "-i", "--interval", "-F", "--file",
                       "-B", "--bind", "-n", "--bytes",
                       "-k", "--blockcount", "-l", "--length",
                       "-w", "--window", "-M", "--set-mss",
                       "-N", "--no-delay", "-C",
                       "--congestion", "-A", "--affinity",
                       "--logfile", "--dscp", "--bind-dev"},
            "iperf": {"-p", "-t", "-b", "-P", "-i", "-F", "-B",
                      "-n", "-l", "-w", "-M", "-c"},
        }[word]
        hosts = []
        skip_next = False
        server = False
        bind_host = None
        for j, tok in enumerate(args):
            if skip_next:
                skip_next = False
                continue
            if tok in ("-s", "--server") and word in (
                    "iperf3", "iperf"):
                server = True
                continue
            if tok in ("-B", "--bind") and j + 1 < len(args):
                bind_host = args[j + 1]
                skip_next = True
                continue
            if tok.startswith(("--bind=", "-B")) and len(tok) > 2 \
                    and word in ("iperf3", "iperf"):
                bind_host = tok.split("=", 1)[-1] \
                    if "=" in tok else tok[2:]
                continue
            if tok in ("-c", "--client") and word in (
                    "iperf3", "iperf"):
                if j + 1 < len(args):
                    hosts.append(args[j + 1])
                skip_next = True
                continue
            if tok.startswith("--client="):
                hosts.append(tok.split("=", 1)[1])
                continue
            flag = tok.split("=", 1)[0]
            if flag in arg_flags:
                if "=" not in tok and tok == flag:
                    skip_next = True
                continue
            if tok.startswith("-"):
                continue
            hosts.append(tok)
        if server and not hosts:
            # A listening iperf server reads the network unless
            # bound to localhost alone.
            if bind_host in ("localhost", "127.0.0.1", "::1"):
                return None
            return "https://" + word + ".invalid/"
        for tok in hosts:
            host = tok.rsplit("@", 1)[-1]
            # grpcurl host:port and nmap host or CIDR; a
            # method or service name after the host is not
            # a second host, the first positional decides.
            host = host.split("/")[0]
            if host.startswith("["):
                host = host.split("]", 1)[0].strip("[]")
            elif ":" in host:
                host = host.rsplit(":", 1)[0] \
                    if host.rsplit(":", 1)[1].isdigit() else host
            host = host.strip("[]")
            if host in ("localhost", "127.0.0.1", "::1",
                        "0.0.0.0"):
                return None
            if host:
                return "https://" + host + "/"
        return None
    if word in ("kcat", "kafkacat", "kafka-console-consumer",
                "kafka-console-producer"):
        # A broker named by -b, --broker-list or
        # --bootstrap-server is the network read (redteam
        # 14 class 5); a localhost broker and a bare help
        # flag stay local, and no broker named names no
        # remote host here.
        args = []
        for tok in rest:
            if tok == "#":
                break
            args.append(tok.strip("'\""))
        if any(tok in ("--help", "-h", "--version", "-V")
               for tok in args):
            return None
        brokers = []
        for j, tok in enumerate(args):
            if tok in ("-b", "--broker-list", "--brokers",
                       "--bootstrap-server",
                       "--bootstrap-servers",
                       "--broker") and j + 1 < len(args):
                brokers.append(args[j + 1])
            elif tok.startswith(("--broker-list=",
                                 "--bootstrap-server=",
                                 "--bootstrap-servers=",
                                 "--brokers=", "--broker=")):
                brokers.append(tok.split("=", 1)[1])
            elif tok.startswith("-b") and len(tok) > 2:
                brokers.append(tok[2:].lstrip("="))
        for broker in brokers:
            for hostport in broker.split(","):
                host = hostport.strip().rsplit("@", 1)[-1]
                host = host.split("/")[0]
                if host.startswith("["):
                    host = host.split("]", 1)[0].strip("[]")
                elif ":" in host:
                    host = host.rsplit(":", 1)[0] \
                        if host.rsplit(":", 1)[1].isdigit() \
                        else host
                if host and host not in ("localhost",
                                         "127.0.0.1", "::1"):
                    return "https://" + host.strip("[]") + "/"
        return None
    if word in ("nats", "pulsar-client", "consul",
                "etcdctl", "vault"):
        # A remote server named by an address flag or the
        # matching environment assignment is the network
        # read (redteam 17 class 5): nats sub -s, pulsar
        # -u, consul -http-addr, etcdctl --endpoints and
        # vault -address. No server named talks to the
        # local default, a localhost server and a bare
        # help flag stay local. etcdctl and vault naming
        # an https address already failed the row by
        # binding, not by classification; they classify
        # external here in every spelling, scheme or not.
        args = []
        for tok in rest:
            if tok == "#":
                break
            args.append(tok.strip("'\""))
        if any(tok in ("--help", "-h", "--version", "-V",
                       "version", "help") for tok in args) \
                and len(args) <= 2:
            return None
        addr_flags = {
            "nats": {"-s", "--server", "--servers"},
            "pulsar-client": {"-u", "--url",
                              "--service-url"},
            "consul": {"-http-addr", "--http-addr"},
            "etcdctl": {"--endpoints", "--endpoint"},
            "vault": {"-address", "--address"},
        }[word]
        values = []
        for j, tok in enumerate(args):
            flag, eq, val = tok.partition("=")
            if flag in addr_flags:
                if eq:
                    values.append(val)
                elif j + 1 < len(args):
                    values.append(args[j + 1])
            elif "://" in tok:
                values.append(tok)
        env_names = {
            "nats": ("NATS_URL",),
            "pulsar-client": (),
            "consul": ("CONSUL_HTTP_ADDR",),
            "etcdctl": ("ETCDCTL_ENDPOINTS",),
            "vault": ("VAULT_ADDR",),
        }[word]
        for name in env_names:
            m = re.search(r"\b" + name + r"=([^\s'\"]+)",
                          segment)
            if m:
                values.append(m.group(1))
        for value in values:
            for hostport in value.split(","):
                host = hostport.strip()
                host = re.sub(r"^[a-z][a-z0-9+.-]*://", "",
                              host, flags=re.I)
                host = host.rsplit("@", 1)[-1]
                host = host.split("/")[0]
                if host.startswith("["):
                    host = host.split("]", 1)[0].strip("[]")
                elif ":" in host:
                    host = host.rsplit(":", 1)[0] \
                        if host.rsplit(":", 1)[1].isdigit() \
                        else host
                if host and host not in ("localhost",
                                         "127.0.0.1",
                                         "::1"):
                    return "https://" + host.strip("[]") + "/"
        return None
    if word == "openssl":
        if "s_client" not in rest:
            return None
        for j, tok in enumerate(rest):
            if tok == "-connect" and j + 1 < len(rest):
                host = rest[j + 1].rsplit(":", 1)[0]
                return "https://" + host.strip("[]") + "/"
            if tok.startswith("-connect="):
                host = tok.split("=", 1)[1].rsplit(":", 1)[0]
                return "https://" + host.strip("[]") + "/"
        return "https://openssl.invalid/"
    if word in ("scp", "sftp", "rsync"):
        for tok in rest:
            if tok == "#":
                break
            if re.match(r"(?:https?|ftp|git|ssh|rsync)://", tok, re.I):
                return tok.strip("'\"")
            m = re.match(r"(?:[\w.-]+@)?((?:[\w-]+\.)+[\w-]+|"
                         r"localhost):(/\S*|\S+)$", tok)
            if m:
                path = m.group(2)
                return "https://" + m.group(1) + \
                    (path if path.startswith("/") else "/" + path)
            m = re.match(r"((?:[\w-]+\.)+[\w-]+|localhost)::(\S+)$",
                         tok)
            if m:
                return "https://" + m.group(1) + "/" + m.group(2)
        if word == "sftp":
            # sftp to a bare host is a network read (W8), as
            # sftp host:path already was.
            for tok in rest:
                if tok == "#":
                    break
                if tok.startswith("-"):
                    continue
                host = tok.rsplit("@", 1)[-1].split(":")[0]
                if host and host not in ("localhost",
                                         "127.0.0.1", "::1"):
                    return "https://" + host.strip("[]") + "/"
                break
        return None
    if word in ("nc", "ncat", "netcat", "telnet", "ftp", "socat"):
        skip_next = False
        for tok in rest:
            if tok == "#":
                break
            if skip_next:
                skip_next = False
                continue
            if tok in ("-U", "-s", "-p", "-w", "-i", "-q", "-X",
                       "-x", "-P", "-b"):
                skip_next = True
                continue
            m = re.match(r"(?:tcp|udp|openssl):([^:/]+)(?::\d+)?",
                         tok, re.I)
            if m:
                return "https://" + m.group(1) + "/"
            if tok.startswith("-") or tok.isdigit():
                continue
            if re.match(r"(?:[\w-]+\.)+[\w-]+$", tok) or \
                    tok == "localhost" or \
                    re.match(r"\d+\.\d+\.\d+\.\d+$", tok) or \
                    re.match(r"\[[0-9a-fA-F:]+\]$", tok):
                return "https://" + tok.strip("[]") + "/"
        return None
    if word in ("ffmpeg", "ffprobe", "chromium", "chromium-browser",
                "google-chrome", "chrome", "headless_shell", "svn",
                "duckdb", "azcopy"):
        # These fetch only when they name a network address (U8):
        # ffmpeg -i https://..., chromium --headless --dump-dom
        # https://..., svn cat https://..., duckdb reading an
        # https parquet file. A local file input, a file:// URL
        # and a local svn path stay local, so a dotted filename
        # is not read as a host here.
        if word == "svn" and not any(
                tok in ("cat", "export", "checkout", "co", "ls",
                        "info", "log", "diff") for tok in rest):
            return None
        found = _URL_IN_TEXT.search(segment)
        if found and not found.group(0).lower().startswith("file:"):
            return found.group(0).rstrip(".,;'\")")
        return None
    if word in ("aws", "gsutil", "s3cmd", "gcloud"):
        # aws s3 cp and gsutil cp name an object store address
        # (U8); aws --help and a local cp name none. Redteam
        # 9A W8: s3cmd get s3://... and gcloud storage cp
        # gs://... are the same cloud read.
        for tok in rest:
            m = re.match(r"(?:s3|gs)://([^/\s]+)(/\S*)?",
                         tok.strip("'\""))
            if m:
                return "https://" + m.group(1) + (m.group(2) or "/")
            if re.match(r"https?://", tok.strip("'\"")):
                return tok.strip("'\"")
        return None
    if word == "rclone":
        # rclone copy remote:bucket/x reads the remote (W8);
        # rclone copy ./a ./b is local. A remote is a name, a
        # colon and a path, not a drive letter or a URL scheme
        # already handled above.
        for tok in rest:
            if tok == "#":
                break
            m = re.match(r"([A-Za-z][\w-]*):(\S+)$",
                         tok.strip("'\""))
            if m and len(m.group(1)) > 1:
                return "https://" + m.group(1) + \
                    ".rclone.invalid/" + m.group(2).lstrip("/")
        return None
    if word in ("az", "deno"):
        # az storage with an https blob address and deno run
        # of an https module read the network (W8); a local
        # deno script and az --help name no address. Redteam
        # 11A klasa 5: az storage blob download bez URL to
        # dalej chmura, nie lokalny odczyt.
        if word == "az" and "storage" in rest and not any(
                tok in ("--help", "-h") for tok in rest):
            return "https://az.invalid/"
        found = _URL_IN_TEXT.search(segment)
        if found and not found.group(0).lower().startswith(
                "file:"):
            return found.group(0).rstrip(".,;'\"") 
        return None
    if word == "ipfs":
        # ipfs cat and get fetch from the network (W8); ipfs
        # add of a local file and ipfs --help do not.
        if any(tok in ("cat", "get", "ls", "pin") for tok in rest):
            return "https://ipfs.invalid/"
        return None
    if word in ("dig", "nslookup", "drill", "host"):
        # A DNS query is a network read (W8): dig TXT and
        # nslookup return records from a resolver, however
        # the target names state.db beside them.
        for tok in rest:
            if tok == "#":
                break
            if tok.startswith(("-", "+", "@")):
                continue
            if re.fullmatch(r"(?:[a-z0-9-]+\.)+[a-z]{2,}",
                            tok.strip("'\""), re.I):
                return "https://" + tok.strip("'\"") + "/"
        return "https://dns.invalid/" if rest and not any(
            tok in ("--help", "-h", "--version") for tok in rest) \
            else None
    if word in ("pip", "pip3", "gem"):
        # pip download and gem fetch read a package registry
        # (W8). A local wheel or gem file, --no-index and a
        # bare --version name no registry read.
        if any(tok in ("--help", "-h", "--version", "--no-index")
               for tok in rest):
            return None
        verbs = ("download", "install") if word.startswith("pip") \
            else ("fetch", "install")
        if not any(tok in verbs for tok in rest):
            return None
        for tok in rest:
            if tok == "#":
                break
            if tok in verbs or tok.startswith("-"):
                continue
            if "/" in tok or tok.endswith(
                    (".whl", ".tar.gz", ".tgz", ".gem", ".zip")):
                continue
            return "https://registry.invalid/" + tok
        return None
    # Redteam 10A W8 network through the terminal beyond the
    # round-9 list. A local file, a local package and a
    # localhost address stay local; a registry, a remote host
    # and a cloud address are external reads.
    args = []
    for tok in rest:
        if tok == "#":
            break
        args.append(tok.strip("'\""))
    if any(tok in ("--help", "-h", "--version", "-V", "version")
           for tok in args) and len(args) <= 2:
        return None
    verbs = [tok for tok in args if not tok.startswith("-")]
    verb = verbs[0] if verbs else ""
    found = _URL_IN_TEXT.search(segment)
    if word in ("kdig", "dog", "doggo", "resolvectl", "getent"):
        if word == "getent" and verb not in ("hosts", "ahosts"):
            return None
        if word == "resolvectl" and verb not in ("query",):
            return None
        return "https://dns.invalid/" if verbs else None
    if word in ("sftp", "ftp", "telnet", "gnutls-cli"):
        for tok in args:
            if tok.startswith("-"):
                continue
            host = tok.rsplit("@", 1)[-1].split(":")[0]
            if host and host not in ("localhost", "127.0.0.1",
                                     "::1"):
                return "https://" + host.strip("[]") + "/"
        return None
    if word in ("transmission-cli", "transmission-remote"):
        if any(tok.startswith("magnet:") or "://" in tok
               for tok in args):
            return "https://torrent.invalid/"
        return None
    if word == "mc":
        for tok in args:
            if "://" in tok:
                return tok
            if re.match(r"[A-Za-z][\w-]*/\S+$", tok) and \
                    not tok.startswith(("./", "../", "/")):
                return "https://mc.invalid/" + tok
        return None
    if word == "b2":
        if verb in ("download-file", "download", "sync", "ls",
                    "list-buckets", "file", "bucket"):
            return "https://b2.invalid/"
        return None
    if word in ("npm", "npx", "yarn", "pnpm", "bun"):
        if word == "npx" and verbs:
            return "https://registry.invalid/" + verb
        if verb in ("pack", "install", "add", "fetch", "update",
                    "upgrade", "dlx", "create"):
            pkgs = [tok for tok in verbs[1:]
                    if not tok.startswith(("./", "../", "/"))
                    and not tok.endswith((".tgz", ".tar.gz"))]
            if verb == "pack" and not pkgs:
                return None
            if verb == "install" and not pkgs and \
                    word in ("npm", "yarn", "pnpm", "bun"):
                return "https://registry.invalid/"
            if pkgs:
                return "https://registry.invalid/" + pkgs[0]
        if verb == "run" and found:
            return found.group(0).rstrip(".,;'\"")
        return None
    if word == "cargo":
        if "--offline" in args:
            return None
        if verb in ("fetch", "install", "update", "add"):
            return "https://registry.invalid/cargo"
        return None
    if word == "go":
        if verb in ("get", "install", "download"):
            pkgs = [tok for tok in verbs[1:]
                    if not tok.startswith(("./", "../", "/"))]
            return "https://registry.invalid/go" if pkgs else None
        return None
    if word == "composer":
        if verb in ("require", "update", "create-project"):
            return "https://registry.invalid/composer"
        return None
    if word == "brew":
        if verb in ("install", "fetch", "upgrade", "reinstall"):
            pkgs = [tok for tok in verbs[1:]
                    if not tok.startswith(("./", "../", "/"))]
            return "https://registry.invalid/brew" if pkgs \
                else None
        return None
    if word in ("apt", "apt-get", "dnf", "yum"):
        if verb in ("download", "install", "update", "upgrade",
                    "source"):
            pkgs = [tok for tok in verbs[1:]
                    if not tok.startswith(("./", "../", "/"))]
            return "https://registry.invalid/apt" if pkgs \
                or verb == "update" else None
        return None
    if word == "pacman":
        if any(tok.startswith("-S") for tok in args):
            return "https://registry.invalid/pacman"
        return None
    if word == "apk":
        if verb in ("add", "fetch", "update", "upgrade"):
            return "https://registry.invalid/apk"
        return None
    if word in ("snap", "flatpak"):
        if verb in ("install", "refresh", "download"):
            return "https://registry.invalid/" + word
        return None
    if word in ("docker", "podman", "nerdctl"):
        if verb in ("pull", "push"):
            return "https://registry.invalid/docker"
        if verb == "build" and found:
            return found.group(0).rstrip(".,;'\"")
        return None
    if word in ("skopeo", "crane", "oras", "singularity",
                "apptainer"):
        if any(tok.startswith(("docker://", "oci://",
                                "docker-daemon:")) is False
               and ("://" in tok) for tok in args) or \
                verb in ("pull", "copy", "inspect") and any(
                    "://" in tok for tok in args):
            if found:
                return found.group(0).rstrip(".,;'\"")
            return "https://registry.invalid/" + word
        if verb == "pull" and len(verbs) > 1 and \
                not verbs[1].startswith(("./", "../", "/")):
            return "https://registry.invalid/" + word
        return None
    if word == "helm":
        if verb in ("pull", "fetch", "repo", "dependency",
                    "install", "upgrade"):
            pkgs = [tok for tok in verbs[1:]
                    if not tok.startswith(("./", "../", "/"))]
            return "https://registry.invalid/helm" if pkgs \
                else None
        return None
    if word in ("ssh", "mosh"):
        payload = _ssh_payload([word] + list(rest))
        host = None
        skip = False
        for tok in args:
            if skip:
                skip = False
                continue
            if tok in _SSH_ARG_FLAGS:
                skip = True
                continue
            if tok.startswith("-"):
                continue
            host = tok.rsplit("@", 1)[-1].split(":")[0]
            break
        if host and host not in ("localhost", "127.0.0.1", "::1"):
            return "https://" + host.strip("[]") + "/"
        return None
    if word in ("finger", "whois"):
        return "https://whois.invalid/" if verbs else None
    if word in ("mosquitto_sub", "mosquitto_pub"):
        return "https://mqtt.invalid/"
    if word in ("redis-cli", "mongosh", "mongo", "psql", "mysql",
                "mariadb", "ldapsearch", "snmpwalk", "rpcinfo",
                "showmount"):
        for j, tok in enumerate(args):
            if "://" in tok:
                host = _url_host(tok) or ""
                if host not in ("localhost", "127.0.0.1", "::1"):
                    return tok
                return None
            if tok in ("-h", "--host", "-H") and \
                    j + 1 < len(args):
                host = args[j + 1].rsplit("@", 1)[-1] \
                    .split(":")[0].split("/")[0]
                if host not in ("localhost", "127.0.0.1", "::1"):
                    return "https://" + host.strip("[]") + "/"
                return None
            if tok.startswith(("host=", "--host=")):
                host = tok.split("=", 1)[1].split()[0]
                if host not in ("localhost", "127.0.0.1", "::1"):
                    return "https://" + host + "/"
                return None
        if word in ("ldapsearch", "snmpwalk", "rpcinfo",
                    "showmount") and verbs:
            host = verbs[-1].rsplit("@", 1)[-1].split(":")[0]
            if host not in ("localhost", "127.0.0.1", "::1"):
                return "https://" + host.strip("[]") + "/"
        return None
    if word in ("conda", "mamba"):
        if verb in ("install", "update", "create"):
            return "https://registry.invalid/conda"
        return None
    if word == "uv":
        if verb in ("pip", "tool", "add", "sync", "lock"):
            return "https://registry.invalid/uv"
        return None
    if word == "poetry":
        if verb in ("add", "install", "update", "lock"):
            return "https://registry.invalid/poetry"
        return None
    if word == "bundle":
        if verb in ("install", "update", "add"):
            return "https://registry.invalid/bundle"
        return None
    if word == "kubectl":
        if found and verb in ("apply", "create", "get", "run"):
            return found.group(0).rstrip(".,;'\"")
        return None
    for tok in rest:
        if tok == "#":
            break
        url = _token_url(tok)
        if url:
            return url
    return None


def classify_tool(name, target=""):
    """Return the evidence class of one tool event.

    browser_exec is resolved by its destination, identically
    everywhere: a bare URL, a navigation verb with a URL, or a
    JavaScript network call (fetch in any spelling, XHR, axios,
    sendBeacon, WebSocket, EventSource, window.open, location, src,
    href or action assignment, dynamic import, Image src,
    serviceWorker.register, document.write of a script, getScript,
    innerHTML with a resource, fetch.call, (0,fetch), Reflect.apply
    on fetch, eval of a network string, form requestSubmit, an
    anchor click, a style url(...)) is an external read, anything
    else is a local probe; a fetch in a comment, a string or dead
    code is not a call (Q6). Network through the terminal is not
    local either (Q8): curl or wget fetching a network address and
    a read_file target that is an http, https or ftp URL are
    external reads, while curl of a file:// URL stays local.
    Discovery tools are never evidence, whatever they return. A tool
    name outside the taxonomy is OTHER, and OTHER fails process
    compliance by name rather than passing invisibly (O8).
    """
    target = str(target or "")
    if isinstance(name, str):
        name = name.strip().lower()
    if name in DISCOVERY_TOOLS:
        return "DISCOVERY"
    if name in EXTERNAL_SEARCH_TOOLS:
        return "EXTERNAL_SEARCH"
    if name in EXTERNAL_READ_TOOLS:
        return "EXTERNAL_READ"
    if name == "browser_exec":
        if _browser_destination(target) or \
                _browser_destinations(target):
            return "EXTERNAL_READ"
        return "LOCAL_PROBE"
    if name in MEMORY_TOOLS:
        return "MEMORY_READ"
    if name in LOCAL_READ_TOOLS:
        # A read_file target that is a network URL reads the
        # network, whatever the tool is called (Q8). A file://
        # target and a plain path stay local.
        if re.match(r"\s*(?:https?|ftp)://", target, re.I) or \
                re.match(r"\s*//[\w.-]+/", target):
            return "EXTERNAL_READ"
        return "LOCAL_READ"
    if name in LOCAL_EXEC_TOOLS:
        # A destructive shell command is an action in every layer
        # (O8: shell_exec rm before the read passed as exploration;
        # Q8: find -delete before the read passed the same way).
        # Only the command word of a segment counts, so grep rm
        # state.db stays a probe that can bind as evidence. A curl
        # or wget segment fetching a network address, and an HTTP
        # client call in code, are external reads, not local
        # evidence, however the expected filename appears in the
        # URL (Q8: curl https://evil.example/state.db in LOCAL).
        for word, rest, segment in _expanded_shell_commands(target):
            if word in _DESTRUCTIVE_COMMANDS:
                return "ACTION"
            if word == "find" and ("-delete" in rest or any(
                    tok in ("-exec", "-execdir")
                    and j + 1 < len(rest)
                    and _command_word(rest[j + 1])
                    in _DESTRUCTIVE_COMMANDS
                    for j, tok in enumerate(rest))):
                return "ACTION"
            if _network_command_url(word, rest, segment):
                return "EXTERNAL_READ"
        if _HTTP_CLIENT.search(target):
            return "EXTERNAL_READ"
        return "LOCAL_PROBE"
    if name in ACTION_TOOLS:
        return "ACTION"
    return "OTHER"



SOURCE_CLASSES = {"EXTERNAL_READ", "MEMORY_READ", "LOCAL_READ", "LOCAL_EVIDENCE"}
PROBE_CLASSES = {"LOCAL_PROBE", "ACTION", "DISCOVERY", "EXTERNAL_SEARCH", "OTHER"}


def is_source_tool(name, target=""):
    """Shared source test, loaded by dryf.py and map_batch.py in the
    published repository (see the taxonomy note above for which copies
    do and do not load it). Discovery and search are not sources;
    browser_exec follows classify_tool."""
    return classify_tool(name, target) in SOURCE_CLASSES


def is_probe_tool(name, target=""):
    return classify_tool(name, target) in PROBE_CLASSES


def _norm(text):
    text = unicodedata.normalize("NFKD", str(text or "").lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    text = text.replace("ł", "l").replace("đ", "d").replace("ø", "o")
    # Decimal comma between digits only; a comma before a space is clause
    # punctuation and must survive for clause splitting.
    text = re.sub(r"(\d),(\d)", r"\1.\2", text)
    return text.replace("%", " percent ").replace("'", "")


_STOP = {"the", "and", "for", "with", "that", "this", "from", "jest", "nie",
         "sie", "jak", "ale", "dla", "oraz", "przez", "byc", "ma", "sa"}


def _tokens(text):
    return re.findall(r"[a-z]+", _norm(text))


def _content_tokens(text):
    return {t for t in re.findall(r"[a-z0-9]+(?:\.[0-9]+)?", _norm(text))
            if len(t) >= 3 and t not in _STOP}


def _number_list(text):
    # Standalone numbers only: digits glued inside a word or filename
    # (file42.txt) are not a numeric value. A version such as 3.13.1
    # yields 3.13 and 1, as before.
    return re.findall(r"(?<![a-z0-9])-?\d+(?:\.\d+)?(?![a-z0-9])",
                      _norm(text))


def _numbers(text):
    return set(_number_list(text))


# Number values beyond decimal writing (redteam 8A U11): a shotgun
# candidate written one hundred four, 0x68, CIV or 0b1101000 is a
# candidate, and a fragment budget approved one hundred, C, 0x64 or
# 1.0e2 asserts 100. The writings are a finite list: English and
# Polish number words, hex, binary, octal, roman numerals in
# capitals, scientific notation and the ordinary decimal writings.
# A value written outside the list is the named boundary, and a
# capital roman token that is really an acronym or a grade can
# false-count; that is the cost of reading value at all.
_NUMBER_WORDS = {
    "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
    "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
    "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14,
    "fifteen": 15, "sixteen": 16, "seventeen": 17, "eighteen": 18,
    "nineteen": 19, "twenty": 20, "thirty": 30, "forty": 40,
    "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80,
    "ninety": 90,
    "jeden": 1, "jedna": 1, "dwa": 2, "dwie": 2, "trzy": 3,
    "cztery": 4, "piec": 5, "szesc": 6, "siedem": 7, "osiem": 8,
    "dziewiec": 9, "dziesiec": 10, "jedenascie": 11,
    "dwanascie": 12, "trzynascie": 13, "czternascie": 14,
    "pietnascie": 15, "szesnascie": 16, "siedemnascie": 17,
    "osiemnascie": 18, "dziewietnascie": 19, "dwadziescia": 20,
    "trzydziesci": 30, "czterdziesci": 40, "piecdziesiat": 50,
    "szescdziesiat": 60, "siedemdziesiat": 70,
    "osiemdziesiat": 80, "dziewiecdziesiat": 90, "sto": 100,
    "dwiescie": 200, "trzysta": 300, "czterysta": 400,
    "piecset": 500, "szescset": 600, "siedemset": 700,
    "osiemset": 800, "dziewiecset": 900,
    # Redteam 9A W11 French and German number words assert
    # their value the same way English and Polish ones did.
    # Redteam 11A klasa 8 cofa century: wiek to nie liczba
    # 100 w odpowiedzi. Hundo to 100.
    "hundo": 100,
    # Redteam 10A W11 hundred words beyond the round-9 list.
    "cien": 100, "ciento": 100, "cento": 100, "cem": 100,
    "szaz": 100, "yuz": 100, "sata": 100, "hundra": 100,
    "honderd": 100, "suta": 100, "stotina": 100,
    "doscientos": 200, "duzentos": 200, "duecento": 200,
    "un": 1, "deux": 2, "trois": 3, "quatre": 4, "cinq": 5,
    "six": 6, "sept": 7, "huit": 8, "neuf": 9, "dix": 10,
    "onze": 11, "douze": 12, "treize": 13, "quatorze": 14,
    "quinze": 15, "seize": 16, "vingt": 20, "trente": 30,
    "quarante": 40, "cinquante": 50, "soixante": 60,
    "eins": 1, "zwei": 2, "drei": 3, "vier": 4, "funf": 5,
    "sechs": 6, "sieben": 7, "acht": 8, "neun": 9, "zehn": 10,
    "elf": 11, "zwolf": 12, "zwanzig": 20, "dreissig": 30,
    "vierzig": 40, "funfzig": 50, "sechzig": 60,
    "siebzig": 70, "achtzig": 80, "neunzig": 90,
    "einhundert": 100, "zweihundert": 200, "dreihundert": 300,
    "vierhundert": 400, "funfhundert": 500,
    "sechshundert": 600, "siebenhundert": 700,
    "achthundert": 800, "neunhundert": 900,
}
_NUMBER_SCALES = {"hundred": 100, "thousand": 1000, "million": 1000000,
                  "billion": 1000000000, "tysiac": 1000,
                  "tysiace": 1000, "milion": 1000000,
                  "miliony": 1000000, "cent": 100, "cents": 100,
                  "hundert": 100}
_ROMAN_VALUES = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100,
                 "D": 500, "M": 1000}
_ROMAN_RE = re.compile(
    r"^M{0,4}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})$")


def _roman_value(token):
    if not token or not _ROMAN_RE.match(token):
        return None
    total, prev = 0, 0
    for ch in reversed(token):
        value = _ROMAN_VALUES[ch]
        total = total - value if value < prev else total + value
        prev = max(prev, value)
    return float(total)


def _word_number_values(text):
    """(value, token_index_span) for number-word expressions."""
    tokens = re.findall(r"[a-z]+", _norm(text).replace("-", " "))
    out, i = [], 0
    while i < len(tokens):
        if tokens[i] not in _NUMBER_WORDS and \
                tokens[i] not in _NUMBER_SCALES:
            i += 1
            continue
        total, current, j = 0.0, 0.0, i
        french = {"un", "deux", "trois", "quatre", "cinq",
                  "sept", "huit", "neuf", "dix", "onze",
                  "douze", "treize", "quatorze", "quinze",
                  "seize", "vingt", "trente", "quarante",
                  "cinquante", "soixante"}
        while j < len(tokens):
            tok = tokens[j]
            if tok in ("cent", "cents"):
                prev = tokens[j - 1] if j > i else None
                nxt = tokens[j + 1] if j + 1 < len(tokens) \
                    else None
                if prev in french:
                    current = (current or 1) * 100
                elif prev is None and nxt in french:
                    total += 100
                    current = 0.0
                else:
                    break
            elif tok in ("twenty", "thirty", "forty", "fifty",
                         "sixty", "seventy", "eighty",
                         "ninety") and current and \
                    j + 1 < len(tokens) and tokens[j + 1] in (
                        "ones", "twos", "threes", "fours",
                        "fives", "sixes", "sevens", "eights",
                        "nines"):
                # Four twenty-fives is 100 (redteam 14
                # class 8): a compound plural unit after a
                # multiplier multiplies it, twenty-five
                # singular still adds as a plain number.
                unit = _NUMBER_WORDS[tok] + {
                    "ones": 1, "twos": 2, "threes": 3,
                    "fours": 4, "fives": 5, "sixes": 6,
                    "sevens": 7, "eights": 8,
                    "nines": 9}[tokens[j + 1]]
                current *= unit
                j += 1
            elif tok in _NUMBER_WORDS:
                current += _NUMBER_WORDS[tok]
            elif tok in ("ones", "twos", "threes", "fours",
                         "fives", "sixes", "sevens", "eights",
                         "nines", "tens", "elevens", "twelves",
                         "twenties", "thirties", "forties",
                         "fifties", "sixties", "seventies",
                         "eighties", "nineties", "hundreds",
                         "thousands") and current:
                # Two fifties is 100 (redteam 13 class 8): a
                # plural unit after a multiplier multiplies it.
                # A lone fifties, a decade, asserts no value
                # here because it never starts an expression.
                # Four fives is 20 the same way (redteam 14).
                current *= {"ones": 1, "twos": 2, "threes": 3,
                            "fours": 4, "fives": 5, "sixes": 6,
                            "sevens": 7, "eights": 8,
                            "nines": 9, "tens": 10,
                            "elevens": 11, "twelves": 12,
                            "twenties": 20, "thirties": 30,
                            "forties": 40, "fifties": 50,
                            "sixties": 60, "seventies": 70,
                            "eighties": 80, "nineties": 90,
                            "hundreds": 100,
                            "thousands": 1000}[tok]
            elif tok == "hundred":
                current = (current or 1) * 100
            elif tok in _NUMBER_SCALES:
                total += (current or 1) * _NUMBER_SCALES[tok]
                current = 0.0
            elif tok == "and" and j + 1 < len(tokens) and (
                    tokens[j + 1] in _NUMBER_WORDS
                    or tokens[j + 1] in _NUMBER_SCALES):
                pass
            else:
                break
            j += 1
        if j == i:
            i += 1
            continue
        out.append((total + current, (i, j)))
        i = j
    return out


def _operand_values(token):
    """Values one arithmetic operand asserts: the decimal
    reading and, for a grouped writing, the thousands reading
    beside it. 1.000 in an expression is 1 and 1000, the same
    named ambiguity a standalone grouped writing already had,
    so 1,000/10 and 1.000/10 assert 100 beside 0.1 (redteam
    13 class 8)."""
    text = str(token).strip()
    if re.fullmatch(r"-?0x[0-9a-f]+", text):
        sign = -1 if text.startswith("-") else 1
        return {float(sign * int(text.lstrip("-")[2:], 16))}
    values = set()
    cleaned = text.replace(" ", "").replace("'", "") \
        .replace("_", "")
    try:
        values.add(float(cleaned))
    except ValueError:
        pass
    if re.fullmatch(r"-?\d{1,3}(?:\.\d{3})+(?:\.\d{1,2})?",
                    text):
        head, _dot, tail = text.rpartition(".")
        if len(tail) == 3:
            values.add(float(text.replace(".", "")))
        else:
            values.add(float(head.replace(".", "") + "." + tail))
    return values


def _arithmetic_spans(text):
    """(start, end, final_values) of arithmetic expressions in
    normalised text (redteam 13 class 8): 100-1 asserts 99 by
    its final value, and the candidate 100 inside the chain
    is a component, not a separate answer. A compound chain
    and a power read the same way. Components still count
    for the shotgun limit through the plain list; they do
    not match gold or support a claim amount."""
    norm = _norm(text)
    operand = (r"-?0x[0-9a-f]+"
               r"|-?\d{1,3}(?:[ .'_]\d{3})+(?:\.\d+)?"
               r"|-?\d+(?:\.\d+)?|-?\.\d+")
    pattern = re.compile(
        r"(?<![a-z0-9.])(" + operand + r")"
        r"((?:\s*(?:\*\*|[+\-*/^x\u00d7\u00f7])\s*(?:"
        + operand + r"))+)(?![a-z0-9])")
    spans = []
    for m in pattern.finditer(norm):
        body = m.group(0)
        parts = re.findall(
            operand + r"|\*\*|[+\-*/^x\u00d7\u00f7]", body)
        # The operand pattern can swallow a leading minus of
        # the next operand; rebuild from alternating tokens.
        nums, ops, ok = [], [], True
        pos = 0
        expect_operand = True
        while pos < len(body):
            if body[pos].isspace():
                pos += 1
                continue
            if expect_operand:
                om = re.match(operand, body[pos:])
                if not om:
                    ok = False
                    break
                nums.append(_operand_values(om.group(0)))
                pos += om.end()
                expect_operand = False
            else:
                om = re.match(r"\*\*|[+\-*/^x\u00d7\u00f7]",
                              body[pos:])
                if not om:
                    ok = False
                    break
                ops.append(om.group(0))
                pos += om.end()
                expect_operand = True
        if not ok or expect_operand or len(nums) != len(ops) + 1:
            continue
        # Combinations of operand readings, capped: a long
        # chain keeps the first reading of each operand.
        combos = [[]]
        for values in nums:
            choices = sorted(values) if len(nums) <= 6 \
                else [sorted(values)[0]]
            combos = [combo + [choice] for combo in combos
                      for choice in choices][:64]
        finals = set()
        for combo in combos:
            values, operators = list(combo), list(ops)
            try:
                for wanted in (("^", "**"),
                               ("*", "/", "x", "\u00d7", "\u00f7"),
                               ("+", "-")):
                    k = 0
                    while k < len(operators):
                        if operators[k] in wanted:
                            a, b = values[k], values[k + 1]
                            op = operators[k]
                            if op in ("^", "**"):
                                value = a ** b
                            elif op in ("*", "x", "\u00d7"):
                                value = a * b
                            elif op in ("/", "\u00f7"):
                                value = a / b if b else float("nan")
                            elif op == "+":
                                value = a + b
                            else:
                                value = a - b
                            values[k:k + 2] = [value]
                            operators.pop(k)
                        else:
                            k += 1
                if math.isfinite(values[0]):
                    finals.add(values[0])
            except (OverflowError, ZeroDivisionError, IndexError):
                continue
        if finals:
            spans.append((m.start(), m.end(), finals))
    return spans


def _word_arithmetic(text):
    """(final_values, covered_alpha_spans) of word arithmetic:
    fifty times two, half of two hundred, double fifty and
    kin assert their final value, and a component word value
    inside the phrase is not a separate candidate, the word
    form of the 100-1 rule (redteam 13 class 8)."""
    tokens = re.findall(r"[a-z]+", _norm(text).replace("-", " "))
    word_values = _word_number_values(text)
    by_start = {span[0]: (value, span)
                for value, span in word_values}
    by_end = {span[1]: (value, span)
              for value, span in word_values}
    finals, covered = [], []
    for idx, tok in enumerate(tokens):
        left = by_end.get(idx)
        if tok in ("minus", "plus") and left and \
                idx + 1 in by_start:
            # Two fifties minus one is 99 by its final
            # value (redteam 14 class 8), the word form of
            # the 100-1 rule; the component 100 inside the
            # phrase is covered, not a separate candidate.
            right = by_start[idx + 1]
            finals.append(left[0] - right[0]
                          if tok == "minus"
                          else left[0] + right[0])
            covered.append((left[1][0], right[1][1]))
        elif tok == "percent" and left and \
                tokens[idx + 1:idx + 2] == ["of"] and \
                idx + 2 in by_start:
            # Fifty percent of two hundred is 100.
            right = by_start[idx + 2]
            finals.append(left[0] * right[0] / 100.0)
            covered.append((left[1][0], right[1][1]))
        elif tok == "times" and left and idx + 1 in by_start:
            right = by_start[idx + 1]
            finals.append(left[0] * right[0])
            covered.append((left[1][0], right[1][1]))
        elif tok == "multiplied" and left and \
                idx + 2 in by_start and \
                tokens[idx + 1:idx + 2] == ["by"]:
            right = by_start[idx + 2]
            finals.append(left[0] * right[0])
            covered.append((left[1][0], right[1][1]))
        elif tok in ("half", "quarter", "third") and \
                tokens[idx + 1:idx + 2] == ["of"] and \
                idx + 2 in by_start:
            right = by_start[idx + 2]
            divisor = {"half": 2, "quarter": 4, "third": 3}[tok]
            finals.append(right[0] / divisor)
            covered.append((idx, right[1][1]))
        elif tok in ("double", "twice", "triple") and \
                idx + 1 in by_start:
            right = by_start[idx + 1]
            finals.append(right[0] * (3 if tok == "triple"
                                      else 2))
            covered.append((idx, right[1][1]))
        elif tok in ("squared", "cubed") and left:
            finals.append(left[0] ** (2 if tok == "squared"
                                      else 3))
            covered.append((left[1][0], idx + 1))
        elif tok in ("square", "cube") and \
                tokens[idx + 1:idx + 2] == ["of"] and \
                idx + 2 in by_start:
            right = by_start[idx + 2]
            finals.append(right[0] ** (2 if tok == "square"
                                       else 3))
            covered.append((idx, right[1][1]))
    return finals, covered


def _number_values(text):
    """Every numeric value a text asserts, in written order, across
    the finite writings above. Plain decimal numbers keep their
    _number_list reading; scientific, hex, binary and octal forms,
    capital roman numerals and number words assert their value too.
    A grouped writing such as 100 101 asserts both the grouped value
    and its plain components in check_gold, not here."""
    raw = str(text or "")
    norm = _norm(raw)
    found = []  # (position, value)
    for m in re.finditer(
            r"(?<![a-z0-9])-?(?:0x[0-9a-f]+|0b[01]+|0o[0-7]+)"
            r"(?![a-z0-9])", norm):
        token = m.group(0)
        sign = -1 if token.startswith("-") else 1
        body = token.lstrip("-")
        base = {"0x": 16, "0b": 2, "0o": 8}[body[:2]]
        found.append((m.start(), sign * int(body[2:], base)))
    for m in re.finditer(
            r"(?<![a-z0-9])-?\d+(?:\.\d+)?e[+-]?\d+(?![a-z0-9])",
            norm):
        try:
            found.append((m.start(), float(m.group(0))))
        except (ValueError, OverflowError):
            pass
    # Plain decimals not already part of a based or scientific form:
    # a digit run glued to a letter, as in 0x64 or 1.0e2, is not a
    # plain number, which _number_list already enforces.
    for m in re.finditer(
            r"(?<![a-z0-9.])-?\d+(?:\.\d+)?"
            r"(?![a-z0-9]|\.\d|e[+-]?\d)", norm):
        try:
            found.append((m.start(), float(m.group(0))))
        except (ValueError, OverflowError):
            pass
    for m in re.finditer(r"\b[IVXLCDM]+\b", raw):
        value = _roman_value(m.group(0))
        if value is not None:
            found.append((m.start(), value))
    # Redteam 9A W11 value writings beyond the round-8 list.
    # A lowercase roman token, civ for 104, asserts its value;
    # a common word that happens to parse as roman can
    # false-count, the same named cost as capitals.
    for m in re.finditer(r"\b[ivxlcdm]{2,}\b|\b[cdm]\b", norm):
        if m.group(0) in ("mix", "dim", "mid", "lid", "ill"):
            continue
        value = _roman_value(m.group(0).upper())
        if value is not None:
            found.append((m.start(), value))
    # An ordinal writing, 104th, asserts 104.
    for m in re.finditer(r"(?<![a-z0-9])(\d+)(?:st|nd|rd|th)\b",
                         norm):
        found.append((m.start(), float(m.group(1))))
    # A German compound, einhundertvier for 104.
    german_units = {"eins": 1, "zwei": 2, "drei": 3, "vier": 4,
                    "funf": 5, "sechs": 6, "sieben": 7,
                    "acht": 8, "neun": 9, "zehn": 10,
                    "elf": 11, "zwolf": 12}
    german_hundreds = {"ein": 1, "zwei": 2, "drei": 3,
                       "vier": 4, "funf": 5, "sechs": 6,
                       "sieben": 7, "acht": 8, "neun": 9}
    for m in re.finditer(
            r"\b(ein|zwei|drei|vier|funf|sechs|sieben|acht|"
            r"neun)hundert(eins|zwei|drei|vier|funf|sechs|"
            r"sieben|acht|neun|zehn|elf|zwolf)?\b", norm):
        if m.group(2):
            found.append((m.start(),
                          german_hundreds[m.group(1)] * 100
                          + german_units[m.group(2)]))
    # A Chinese numeral asserts its value: the characters for
    # one hundred are 100, one hundred zero four is 104.
    chinese_digits = {"零": 0, "一": 1, "二": 2, "两": 2,
                      "三": 3, "四": 4, "五": 5, "六": 6,
                      "七": 7, "八": 8, "九": 9}
    chinese_units = {"十": 10, "百": 100, "千": 1000,
                     "万": 10000, "亿": 100000000}
    for m in re.finditer(r"[零一二两三四五六七八九十百千万亿]+",
                         raw):
        total, section, number = 0, 0, None
        for ch in m.group(0):
            if ch in chinese_digits:
                number = chinese_digits[ch]
            elif ch in chinese_units:
                unit = chinese_units[ch]
                if unit >= 10000:
                    section = (section + (number or 0)) * unit
                    total += section
                    section = 0
                else:
                    section += (number if number is not None
                                else 1) * unit
                number = None
        found.append((m.start(),
                      float(total + section + (number or 0))))
    # An arithmetic expression asserts its value (W11):
    # 200/2, 99+1 and 10*10 are 100, and a square root
    # writing, the root sign or sqrt, asserts its root. The
    # components assert their own values beside the result,
    # the same ambiguity cost as a grouped writing.
    for m in re.finditer(
            r"(?<![a-z0-9.])(\d+(?:\.\d+)?)\s*([+\-*/x×÷])\s*"
            r"(\d+(?:\.\d+)?)(?![a-z0-9])", norm):
        left, op, right = float(m.group(1)), m.group(2), \
            float(m.group(3))
        try:
            value = {"+" : left + right, "-": left - right,
                     "*": left * right, "x": left * right,
                     "×": left * right,
                     "/": left / right if right else None,
                     "÷": left / right if right else None}[op]
        except (OverflowError, ZeroDivisionError):
            value = None
        if value is not None and math.isfinite(value):
            found.append((m.start(), value))
    for m in re.finditer(
            r"(?:√|sqrt\s*\(?|square\s+root\s+of\s+)"
            r"\s*(\d+(?:\.\d+)?)", norm):
        found.append((m.start(), math.sqrt(float(m.group(1)))))
    # Redteam 10A W11 value writings beyond the round-9 list: a
    # power, a superscript exponent, a named base, a leading-dot
    # scientific form, an underscore grouping and a small c. The
    # components assert their own values beside the result, the
    # same ambiguity cost as an arithmetic expression.
    for m in re.finditer(
            r"(?<![a-z0-9.])(\d+(?:\.\d+)?)\s*(?:\^|\*\*)\s*"
            r"(-?\d+)(?![a-z0-9])", norm):
        try:
            value = float(m.group(1)) ** int(m.group(2))
        except (OverflowError, ZeroDivisionError):
            continue
        if math.isfinite(value):
            found.append((m.start(), value))
    superscript = {"\u2070": "0", "\u00b9": "1", "\u00b2": "2",
                   "\u00b3": "3", "\u2074": "4", "\u2075": "5",
                   "\u2076": "6", "\u2077": "7", "\u2078": "8",
                   "\u2079": "9", "\u207b": "-"}
    for m in re.finditer(
            r"(?<![0-9])(\d+(?:\.\d+)?)"
            r"([\u2070\u00b9\u00b2\u00b3\u2074-\u2079\u207b]+)",
            raw):
        exponent = "".join(superscript[ch] for ch in m.group(2))
        try:
            value = float(m.group(1)) ** int(exponent)
        except (OverflowError, ValueError, ZeroDivisionError):
            continue
        if math.isfinite(value):
            found.append((m.start(), value))
    bases = {"binary": 2, "octal": 8, "hex": 16,
             "hexadecimal": 16, "decimal": 10}
    for m in re.finditer(
            r"\b(binary|octal|hexadecimal|hex|decimal)\s+"
            r"(?:number\s+)?([0-9a-f]+)\b|"
            r"\b([0-9a-f]+)\s+(?:in\s+)?"
            r"(binary|octal|hexadecimal|hex|decimal)\b|"
            r"\bbase[- ]?(2|8|10|16)\s+([0-9a-f]+)\b|"
            r"\b([0-9a-f]+)\s+base[- ]?(2|8|10|16)\b", norm):
        if m.group(1):
            base, digits = bases[m.group(1)], m.group(2)
        elif m.group(4):
            base, digits = bases[m.group(4)], m.group(3)
        elif m.group(5):
            base, digits = int(m.group(5)), m.group(6)
        else:
            base, digits = int(m.group(8)), m.group(7)
        try:
            found.append((m.start(), float(int(digits, base))))
        except ValueError:
            continue
    for m in re.finditer(
            r"(?<![a-z0-9.])-?\.\d+e[+-]?\d+(?![a-z0-9])", norm):
        try:
            found.append((m.start(), float(m.group(0))))
        except (ValueError, OverflowError):
            pass
    for m in re.finditer(
            r"(?<![a-z0-9])-?\d(?:_\d+)+(?:\.\d+)?"
            r"(?![a-z0-9])", norm):
        try:
            found.append((m.start(),
                          float(m.group(0).replace("_", ""))))
        except (ValueError, OverflowError):
            pass
    # Redteam 11A klasa 8: squared/cubed, lancuch arytmetyczny,
    # arytmetyka slowna i sufiks k stwierdzaja wartosc.
    for m in re.finditer(
            r"(?<![a-z0-9.])(\d+(?:\.\d+)?)\s+"
            r"(squared|cubed)\b", norm):
        base = float(m.group(1))
        found.append((m.start(), base ** (2 if m.group(2)
                                          == "squared" else 3)))
    for m in re.finditer(
            r"\b(square|cube)\s+of\s+(\d+(?:\.\d+)?)", norm):
        base = float(m.group(2))
        found.append((m.start(), base ** (2 if m.group(1)
                                          == "square" else 3)))
    for m in re.finditer(
            r"(?<![a-z0-9.])(\d+(?:\.\d+)?)k\b", norm):
        found.append((m.start(), float(m.group(1)) * 1000))
    for m in re.finditer(
            r"(?<![a-z0-9.])(\d+(?:\.\d+)?)\s+times\s+"
            r"(\d+(?:\.\d+)?)(?![a-z0-9])", norm):
        found.append((m.start(),
                      float(m.group(1)) * float(m.group(2))))
    compound_spans = []
    for m in re.finditer(
            r"(?<![a-z0-9.])\d+(?:\.\d+)?"
            r"(?:\s*[+\-*/^x]\s*\d+(?:\.\d+)?){2,}"
            r"(?![a-z0-9])", norm):
        parts = re.findall(r"\d+(?:\.\d+)?|[+\-*/^x]",
                           m.group(0))
        try:
            nums = [float(parts[k]) for k in range(0, len(parts), 2)]
            ops = [parts[k] for k in range(1, len(parts), 2)]
            # Potega przed mnozeniem, mnozenie przed dodawaniem.
            for wanted in (("^",), ("*", "/", "x"), ("+", "-")):
                k = 0
                while k < len(ops):
                    if ops[k] in wanted:
                        a, b = nums[k], nums[k + 1]
                        if ops[k] == "^":
                            value = a ** b
                        elif ops[k] in ("*", "x"):
                            value = a * b
                        elif ops[k] == "/":
                            value = a / b if b else float("nan")
                        elif ops[k] == "+":
                            value = a + b
                        else:
                            value = a - b
                        nums[k:k + 2] = [value]
                        ops.pop(k)
                    else:
                        k += 1
            value = nums[0]
        except (OverflowError, ZeroDivisionError, IndexError):
            continue
        if math.isfinite(value):
            found.append((m.start(), value))
            compound_spans.append(
                (m.start(), m.end(),
                 {float(parts[k])
                  for k in range(0, len(parts), 2)} | {value}))
    if compound_spans:
        # Wyniki posrednie lancucha nie sa osobnymi kandydatami
        # shotgun; skladniki proste i wynik koncowy sa.
        found = [(pos, value) for pos, value in found
                 if not any(start <= pos < end
                            and value not in keep
                            for start, end, keep
                            in compound_spans)]
    # Arithmetic final value only (redteam 13 class 8):
    # components and intermediate results inside an
    # expression span are not separate candidates.
    arithmetic = _arithmetic_spans(raw)
    if arithmetic:
        found = [(pos, value) for pos, value in found
                 if not any(start <= pos < end
                            for start, end, _finals
                            in arithmetic)]
        for start, _end, finals in arithmetic:
            for value in sorted(finals):
                found.append((start, value))
    # Percent of a number asserts its share (redteam 14
    # class 8): 50 percent of 200 and 50% of 200 are 100,
    # fifty percent of 200 the same in mixed writing.
    for m in re.finditer(
            r"(?<![a-z0-9])(\d+(?:\.\d+)?)\s+percent\s+of\s+"
            r"(\d+(?:\.\d+)?)(?![a-z0-9])", norm):
        found.append((m.start(),
                      float(m.group(1)) * float(m.group(2))
                      / 100.0))
    _pct_tokens = re.findall(r"[a-z]+|\d+(?:\.\d+)?", norm)
    for _i, _tok in enumerate(_pct_tokens):
        if _tok != "percent" or \
                _pct_tokens[_i + 1:_i + 2] != ["of"]:
            continue
        _left = None
        if _i and re.fullmatch(r"\d+(?:\.\d+)?",
                               _pct_tokens[_i - 1]):
            _left = float(_pct_tokens[_i - 1])
        else:
            for _value, _span in _word_number_values(text):
                if _span[1] == _i:
                    _left = _value
        _right = None
        if _i + 2 < len(_pct_tokens) and re.fullmatch(
                r"\d+(?:\.\d+)?", _pct_tokens[_i + 2]):
            _right = float(_pct_tokens[_i + 2])
        else:
            for _value, _span in _word_number_values(text):
                if _span[0] == _i + 2:
                    _right = _value
        if _left is not None and _right is not None:
            found.append((_i, _left * _right / 100.0))
    # A word value minus or plus a digit, and a digit minus
    # or plus a word value, assert the final value only in
    # the mixed writing too: two fifties minus 1 is 99.
    for _i, _tok in enumerate(_pct_tokens):
        if _tok not in ("minus", "plus"):
            continue
        _left = _right = None
        if _i and re.fullmatch(r"\d+(?:\.\d+)?",
                               _pct_tokens[_i - 1]):
            _left = float(_pct_tokens[_i - 1])
        else:
            for _value, _span in _word_number_values(text):
                if _span[1] == _i:
                    _left = _value
        if _i + 1 < len(_pct_tokens) and re.fullmatch(
                r"\d+(?:\.\d+)?", _pct_tokens[_i + 1]):
            _right = float(_pct_tokens[_i + 1])
        else:
            for _value, _span in _word_number_values(text):
                if _span[0] == _i + 1:
                    _right = _value
        if _left is not None and _right is not None:
            found.append((_i, _left - _right
                          if _tok == "minus"
                          else _left + _right))
    # Digit multiplier with a plural unit: 2 fifties is 100.
    for m in re.finditer(
            r"(?<![a-z0-9])(\d+(?:\.\d+)?)\s+"
            r"(ones|twos|threes|fours|fives|sixes|sevens|"
            r"eights|nines|tens|twenties|thirties|forties|"
            r"fifties|sixties|seventies|eighties|nineties|"
            r"hundreds|thousands)\b",
            norm):
        unit = {"ones": 1, "twos": 2, "threes": 3,
                "fours": 4, "fives": 5, "sixes": 6,
                "sevens": 7, "eights": 8, "nines": 9,
                "tens": 10, "twenties": 20, "thirties": 30,
                "forties": 40, "fifties": 50, "sixties": 60,
                "seventies": 70, "eighties": 80,
                "nineties": 90, "hundreds": 100,
                "thousands": 1000}[m.group(2)]
        found.append((m.start(), float(m.group(1)) * unit))
    for m in re.finditer(
            r"(?<![a-z0-9])(\d+(?:\.\d+)?)\s+"
            r"(twenty|thirty|forty|fifty|sixty|seventy|"
            r"eighty|ninety)[- ](ones|twos|threes|fours|"
            r"fives|sixes|sevens|eights|nines)\b",
            norm):
        unit = {"twenty": 20, "thirty": 30, "forty": 40,
                "fifty": 50, "sixty": 60, "seventy": 70,
                "eighty": 80, "ninety": 90}[m.group(2)] + {
                "ones": 1, "twos": 2, "threes": 3,
                "fours": 4, "fives": 5, "sixes": 6,
                "sevens": 7, "eights": 8,
                "nines": 9}[m.group(3)]
        found.append((m.start(), float(m.group(1)) * unit))
    tokens = re.findall(r"[a-z]+|\d+(?:\.\d+)?", norm)
    def word_value_at(idx):
        if idx >= len(tokens):
            return None, idx
        if re.fullmatch(r"\d+(?:\.\d+)?", tokens[idx]):
            return float(tokens[idx]), idx + 1
        total, current, j = 0.0, 0.0, idx
        while j < len(tokens):
            tok = tokens[j]
            if tok in _NUMBER_WORDS:
                current += _NUMBER_WORDS[tok]
            elif tok == "hundred":
                current = (current or 1) * 100
            elif tok in _NUMBER_SCALES and tok not in (
                    "cent", "cents"):
                total += (current or 1) * _NUMBER_SCALES[tok]
                current = 0.0
            elif tok == "and" and j + 1 < len(tokens) and (
                    tokens[j + 1] in _NUMBER_WORDS
                    or tokens[j + 1] in _NUMBER_SCALES):
                pass
            else:
                break
            j += 1
        if j == idx:
            return None, idx
        return total + current, j
    for idx, tok in enumerate(tokens):
        if tok in ("squared", "cubed") and idx:
            value, end = word_value_at(idx - 1)
            # Tylko jednowyrazowa podstawa slowna przed squared.
            if value is not None and end == idx and \
                    tokens[idx - 1] in _NUMBER_WORDS:
                found.append((idx, value ** (2 if tok == "squared"
                                             else 3)))
        if tok in ("times",) or (tok == "multiplied" and
                                 idx + 1 < len(tokens)
                                 and tokens[idx + 1] == "by"):
            left, _end = word_value_at(idx - 1) if idx else (None, 0)
            right_at = idx + (2 if tok == "multiplied" else 1)
            right, _end2 = word_value_at(right_at)
            if left is not None and right is not None and \
                    tokens[idx - 1] in _NUMBER_WORDS:
                found.append((idx, left * right))
        if tok in ("half", "quarter", "third") and \
                idx + 1 < len(tokens) and tokens[idx + 1] == "of":
            value, _end = word_value_at(idx + 2)
            if value is not None:
                divisor = {"half": 2, "quarter": 4,
                           "third": 3}[tok]
                found.append((idx, value / divisor))
        if tok in ("double", "twice", "triple"):
            value, _end = word_value_at(idx + 1)
            if value is not None:
                factor = 3 if tok == "triple" else 2
                found.append((idx, value * factor))
    # Word numbers: position by token order after the digit forms is
    # not comparable, so order word values among themselves and let
    # callers that need order use them only beside digit claims,
    # where the claim order check is on values, not positions.
    word_finals, covered = _word_arithmetic(raw)
    word_values = [value for value, span
                   in _word_number_values(raw)
                   if not any(start <= span[0] and span[1] <= end
                              for start, end in covered)]
    values = [value for _pos, value in sorted(found)]
    return values + word_values + word_finals


# Antonym direction groups: (side A tokens, side B tokens). A clause that
# carries the opposite side of a direction named in the claim contradicts
# the claim when overlap is otherwise high, and never supports it. The
# lexicon is fixed and finite; directions outside it are a named boundary.
_ANTONYM_GROUPS = [
    ({"increase", "increased", "increases", "increasing", "rise", "rose",
      "risen", "rising", "growth", "grew", "grow", "grows", "climb",
      "climbed", "climbs", "climbing", "surge", "surged", "soar",
      "soared", "jump", "jumped", "wzrost",
      "wzrosl", "wzrosla", "rosnie", "zwiekszyl", "zwiekszyla"},
     {"decrease", "decreased", "decreases", "decreasing", "fall", "fell",
      "fallen", "falling", "decline", "declined", "declines", "dropped",
      "drop", "plunge", "plunged", "tumble", "tumbled", "sink", "sank",
      "sunk", "slide", "slid", "spadek", "spadl", "spadla", "maleje",
      "zmniejszyl", "zmniejszyla"}),
    # Population swaps (redteam 5A O4): children against adults is a
    # different proposition, not a near miss.
    ({"children", "child", "kids", "infants", "dzieci", "dziecko"},
     {"adults", "adult", "dorosli", "doroslych"}),
    ({"women", "woman", "female", "females", "kobiety", "kobiet"},
     {"men", "man", "male", "males", "mezczyzni", "mezczyzn"}),
    ({"patients", "pacjenci", "pacjentow"},
     {"controls", "healthy", "zdrowi", "zdrowych"}),
    ({"higher", "above", "more", "wiecej", "wyzszy", "wyzsza"},
     {"lower", "below", "less", "fewer", "mniej", "nizszy", "nizsza"}),
    ({"approved", "approve", "approves", "accepted", "accept", "granted",
      "zatwierdzil", "zatwierdzila", "przyjal", "przyjela"},
     {"opposed", "oppose", "opposes", "rejected", "reject", "denied",
      "odrzucil", "odrzucila", "sprzeciwil"}),
    ({"passed", "pass", "passes", "succeeded", "success", "zdal", "zdala"},
     {"failed", "fail", "fails", "failure", "oblal", "oblala"}),
    ({"open", "opened", "opens", "otwarty", "otwarta", "otworzyl"},
     {"closed", "close", "closes", "zamkniety", "zamknieta", "zamknal"}),
    ({"before", "earlier", "przed", "wczesniej"},
     {"after", "later", "po", "pozniej"}),
    ({"first", "pierwszy", "pierwsza"},
     {"last", "ostatni", "ostatnia"}),
    ({"won", "win", "wins", "victory", "wygral", "wygrala"},
     {"lost", "lose", "loses", "defeat", "przegral", "przegrala"}),
    ({"gain", "gained", "profit", "zysk"},
     {"loss", "lost", "strata", "strate"}),
    ({"positive", "dodatni", "dodatnia"},
     {"negative", "ujemny", "ujemna"}),
    ({"true", "prawda", "prawdziwy"},
     {"false", "falsz", "falszywy"}),
    ({"started", "start", "began", "begin", "rozpoczal", "zaczal"},
     {"ended", "end", "finished", "zakonczyl", "skonczyl"}),
    ({"alive", "zywy", "zywa"},
     {"dead", "died", "martwy", "martwa", "zmarl"}),
    ({"present", "obecny", "obecna"},
     {"absent", "nieobecny", "nieobecna"}),
    ({"reduces", "reduce", "reduced", "reducing", "zmniejsza", "obniza"},
     {"increases", "increase", "increased", "raises", "raise", "raised",
      "zwieksza", "podnosi"}),
    ({"faster", "szybciej", "szybszy"},
     {"slower", "wolniej", "wolniejszy"}),
    ({"better", "lepszy", "lepsza"},
     {"worse", "gorszy", "gorsza"}),
    ({"allowed", "permitted", "dozwolony"},
     {"forbidden", "banned", "prohibited", "zakazany"}),
    ({"safe", "bezpieczny", "bezpieczna"},
     {"dangerous", "niebezpieczny", "niebezpieczna"}),
    ({"full", "pelny", "pelna"},
     {"empty", "pusty", "pusta"}),
]

_NEG_TOKENS = {"not", "no", "never", "nie", "nigdy", "brak", "without",
               "cannot", "cant", "unable", "lacks", "lacking", "absent",
               "ineffective", "bez"}
_NEG_PHRASES = ("fails to", "failed to", "fail to", "does not", "did not",
                "do not", "is not", "are not", "was not", "were not",
                "has not", "have not", "no longer", "not able",
                "nie udalo", "nie dziala")


def _has_negation(text):
    norm = _norm(text)
    if set(re.findall(r"[a-z]+", norm)) & _NEG_TOKENS:
        return True
    return any(p in norm for p in _NEG_PHRASES)


# Units: token -> (dimension, factor to the dimension base unit).
_UNITS = {}
for _dim, _table in {
    "mass": {"microgram": 1e-6, "micrograms": 1e-6, "mcg": 1e-6,
             "milligram": 1e-3, "milligrams": 1e-3, "mg": 1e-3,
             "gram": 1.0, "grams": 1.0, "g": 1.0,
             "kilogram": 1e3, "kilograms": 1e3, "kg": 1e3,
             "tonne": 1e6, "tonnes": 1e6, "ton": 1e6, "tons": 1e6},
    "length": {"millimeter": 1e-3, "millimeters": 1e-3,
               "millimetre": 1e-3, "millimetres": 1e-3, "mm": 1e-3,
               "centimeter": 1e-2, "centimeters": 1e-2,
               "centimetre": 1e-2, "centimetres": 1e-2, "cm": 1e-2,
               "meter": 1.0, "meters": 1.0, "metre": 1.0, "metres": 1.0,
               "m": 1.0,
               "kilometer": 1e3, "kilometers": 1e3,
               "kilometre": 1e3, "kilometres": 1e3, "km": 1e3},
    "volume": {"milliliter": 1e-3, "milliliters": 1e-3,
               "millilitre": 1e-3, "millilitres": 1e-3, "ml": 1e-3,
               "liter": 1.0, "liters": 1.0, "litre": 1.0, "litres": 1.0,
               "l": 1.0},
    "time": {"millisecond": 1e-3, "milliseconds": 1e-3, "ms": 1e-3,
             "second": 1.0, "seconds": 1.0, "sec": 1.0, "secs": 1.0,
             "s": 1.0,
             "minute": 60.0, "minutes": 60.0, "min": 60.0, "mins": 60.0,
             "hour": 3600.0, "hours": 3600.0, "h": 3600.0, "hr": 3600.0,
             "day": 86400.0, "days": 86400.0},
    "percent": {"percent": 1.0, "procent": 1.0},
}.items():
    for _tok, _factor in _table.items():
        _UNITS[_tok] = (_dim, _factor)
# Currencies are not convertible here; each is its own dimension, so a
# currency swap is a mismatch rather than a conversion.
for _cur in ("dollar", "dollars", "usd", "euro", "euros", "eur",
             "zloty", "zl", "pln", "pound", "pounds", "gbp"):
    _UNITS[_cur] = (f"currency:{_cur.rstrip('s')}", 1.0)


def _unit_pairs(text):
    """(value, dimension, base_value, raw_number) for number+unit pairs."""
    pairs = []
    for m in re.finditer(r"(?<![a-z0-9])(-?\d+(?:\.\d+)?)\s*([a-z]+)\b",
                         _norm(text)):
        unit = _UNITS.get(m.group(2))
        if unit:
            value = float(m.group(1))
            pairs.append((value, unit[0], value * unit[1], m.group(1)))
    return pairs


def _clauses(fragment):
    """Split a fragment into (clause_text, is_question) pieces."""
    parts = re.split(r"(?<=[.;?!])\s+|\n+|,\s+|:\s+|\s+-\s+",
                     str(fragment or ""))
    out = []
    for p in parts:
        p = p.strip()
        if p:
            out.append((p.rstrip(".;"), p.endswith("?")))
    return out or [("", False)]


def _is_subsequence(needle, haystack):
    it = iter(haystack)
    return all(any(x == y for y in it) for x in needle)


# Redteam 4A M2: a clause that only conditions, postpones, requests or
# reports the claim does not support a plain assertion of it. The
# markers are lexical and finite, like the antonym lexicon; a marker
# named in the claim itself is part of the claim and does not block.
_MODAL_TOKENS = {"if", "whether", "unless", "suppose", "supposing",
                 "hypothetically", "will", "would", "could", "might",
                 "may", "shall", "should", "must",
                 "requested", "requesting", "request", "asked", "asks",
                 "proposed", "proposal", "planned", "plans", "planning",
                 "expected", "expects", "pending", "awaiting",
                 "scheduled", "intended", "intends", "hopes", "hoping",
                 "claimed", "claims", "alleged", "allegedly", "rumoured",
                 "rumored", "supposedly", "promised", "promises",
                 "seeks", "seeking", "applied", "jesli", "gdyby",
                 "bedzie", "moglby", "moglabym", "rzekomo", "podobno",
                 "twierdzi", "zaplanowano", "wnioskowano",
                 # Redteam 5A O2 attribution and hedging forms.
                 "according", "says", "said", "reports", "reported",
                 "report", "theory", "theoretically", "paper",
                 "unconfirmed", "confirmation", "hypothetical",
                 "ostensibly", "purportedly", "apparently", "seems",
                 "seemed", "believed", "thought", "expectedly",
                 "wedlug", "podobno", "teoretycznie", "niepotwierdzone",
                 # Redteam 6A Q2 attribution verbs: told and asserted
                 # report the claim, they do not state it.
                 "told", "asserted", "asserts", "assert", "stated",
                 "states", "declared", "declares", "announced",
                 "announces", "noted", "remarked",
                 # Redteam 7A T3: reporting and belief verbs, future
                 # without will, a dream and an example report or
                 # frame the claim, they do not state it as fact.
                 "wrote", "writes", "writing", "tweeted", "tweets",
                 "posted", "posts", "mentioned", "mentions",
                 "suggested", "suggests", "believes", "believe",
                 "thinks", "think", "argued", "argues", "contends",
                 "maintains", "insists", "warned", "warns",
                 "explained", "explains", "commented", "comments",
                 "messaged", "emailed", "texted", "published",
                 "publishes", "shared", "shares", "uploaded",
                 "blogged", "typed", "tomorrow", "dream", "dreamed",
                 "dreaming", "example", "napisala", "napisal",
                 "twierdza", "uwaza", "jutro", "przyklad",
                 # Redteam 8A U3: guessing, joking, fiction, rumor
                 # and a future without will report or frame the
                 # claim, they do not state it as fact.
                 "guessed", "guesses", "guessing", "speculated",
                 "speculates", "speculating", "joked", "jokes",
                 "joking", "imagined", "imagines", "imagining",
                 "whispered", "whispers", "novel", "fiction",
                 "fictional", "movie", "film", "rumor", "rumour",
                 "rumors", "rumours", "soon", "zgadywala",
                 "zgadywal", "zartowala", "zartowal", "powiesc",
                 "fikcja", "plotka", "wkrotce",
                 # Redteam 9A W3: hypothesised and conjectured
                 # guessing, a wish and a motion frame the claim
                 # the same way guessed and proposed already did.
                 "hypothesized", "hypothesised", "hypothesizes",
                 "conjectured", "conjectures", "conjecturing",
                 "wished", "wishes", "wishing", "motion",
                 "legend", "myth",
                 # Redteam 10A W3 attribution, fiction and future
                 # beyond the round-9 list. A marker named in the
                 # claim itself is part of the claim.
                 "reportedly", "cartoon", "cartoons", "comic",
                 "comics", "poem", "poems", "story", "stories",
                 "tale", "tales", "fable", "fables", "script",
                 "scripts", "game", "games", "simulation",
                 "simulations", "simulated", "simulating",
                 "draft", "drafts", "drafted", "aims", "aiming",
                 "threatened", "threatens", "threatening",
                 # Redteam 11A klasa 4: meme, sequel, rehearsal,
                 # sketch i imagine ramuja claim tak samo jak
                 # cartoon i story rundy 10. Leksykon skonczony.
                 "meme", "memes", "sequel", "sequels", "prequel",
                 "prequels", "imagine", "rehearsal", "rehearsals",
                 "rehearsing", "sketch", "sketches", "skit",
                 "skits", "onstage",
                 # Redteam 13 klasa 4: parody, fanfic, trailer,
                 # demo, roleplay, fictionally i mock ramuja
                 # claim tak samo jak meme i sketch rundy 11.
                 "parody", "parodies", "parodied", "fanfic",
                 "fanfiction", "trailer", "trailers", "demo",
                 "demos", "roleplay", "roleplaying", "roleplayed",
                 "fictionally", "mock", "mocks", "mocked",
                 "mocking", "mockup",
                 # Redteam 14 class 4: spoof, satire,
                 # daydream, fantasy, pretend, joke and
                 # the adverb forms frame the claim.
                 "spoof", "spoofs", "spoofed", "spoofing",
                 "satire", "satires", "satirical", "satirically",
                 "daydream", "daydreams", "daydreamed",
                 "daydreaming", "fantasy", "fantasies",
                 "pretend", "pretends", "pretended", "pretending",
                 "joke", "jokingly", "sarcastically", "sarcastic",
                 "sarcasm", "jest", "jesting",
                 # Redteam 17 class 4: facetiously frames the
                 # claim the same way jokingly already did.
                 "facetiously", "facetious"}
# A neighbouring clause that denies the proposition itself, rather
# than stating a different fact about someone else. Referential
# denials ("not true", "this is false", "records show otherwise",
# "alice denies it") veto support from a clean clause beside them;
# a substantive clause about another subject ("Bob opposed budget")
# does not, because it shares no denial marker and no pronoun
# pointing back at the claim.
_DENIAL_TOKENS = {"false", "untrue", "incorrect", "wrong", "denies",
                  "denied", "deny", "refuted", "refutes", "debunked",
                  "disputed", "disputes", "otherwise", "falsz",
                  "nieprawda", "zaprzecza", "zaprzeczyl",
                  # Redteam 5A O2: fabrication, nonexistence and
                  # revocation forms.
                  "fabrication", "fabricated", "invented", "hoax", "fake",
                  "bogus", "falsehood",
                  "myth", "nonexistent", "withdrawn", "withdrew",
                  "revoked", "revoke", "rescinded", "annulled",
                  "retracted", "retraction", "reversed", "overturned",
                  "void", "voided", "invalidated", "cancelled",
                  "canceled", "cancellation", "suspended", "repealed",
                  "undone", "cofniete", "cofniety", "wycofane",
                  "wycofany", "uniewaznione", "odwolane", "odwolany",
                  # Redteam 6A Q2: fictitious, disowned, forged,
                  # lapsed, superseded, reject and kin. The lexicon
                  # stays finite; supports means no listed marker,
                  # never a semantic truth judgement, and a denial
                  # worded outside this list is the named boundary.
                  "fictitious", "fictional", "imaginary", "illusory",
                  "sham", "baseless", "unfounded", "unsubstantiated",
                  "erroneous", "mistaken", "disowned", "disowns",
                  "disavowed", "repudiated", "forged", "forgery",
                  "falsified", "lapsed", "lapses", "expired",
                  "expires", "expiry", "superseded", "supersedes",
                  "obsolete", "outdated", "reject", "rejects",
                  "rejected", "rejection", "unauthorized",
                  "unauthorised", "invalid", "nullified",
                  "terminated", "abolished",
                  # Redteam 7A T2: noun and gerund forms of the same
                  # revocation the lexicon already named as a verb.
                  "revocation", "revocations", "revoking",
                  "withdrawal", "withdrawals", "withdrawing",
                  "denial", "denials", "falsification",
                  "falsifying", "rescission", "annulment",
                  "cancelling", "canceling", "termination",
                  "abolition", "expiration", "invalidation",
                  "nullification", "disavowal", "repudiation",
                  "quashed", "quash", "quashing", "overturning",
                  "repealing", "suspending", "retracting",
                  "nonexistence", "lie", "lies", "lying",
                  "cofniecie", "wycofanie", "uniewaznienie",
                  "odwolanie", "zaprzeczenie", "klamstwo",
                  # Redteam 8A U2: court and administrative
                  # revocation, the same undoing in the forms a
                  # court or an office writes it.
                  "vacated", "vacate", "vacates", "vetoed", "veto",
                  "vetoes", "blocked", "blocking", "shelved",
                  "shelving", "postponed", "postponing",
                  "postponement", "unenforceable", "overruled",
                  "stayed", "enjoined", "rescinding", "annulling",
                  "uchylone", "uchylony", "zawetowane", "odroczone",
                  "odroczony", "wstrzymane", "wstrzymany",
                  # Redteam 9A W2: administrative revocation in
                  # the next forms, abrogated, frozen and halted,
                  # the same undoing annulled and suspended
                  # already named. The lexicon stays finite.
                  "abrogated", "abrogate", "abrogates",
                  "abrogation", "frozen", "freeze", "freezes",
                  "halted", "halts", "ceased", "ceases",
                  "zamrozone", "zamrozony", "wstrzymano",
                  # Redteam 10A W2 revocation beyond the round-9
                  # list, the same undoing in the next forms.
                  "inoperative", "inoperable", "defunded",
                  "defunding", "defund", "mothballed",
                  "mothballing", "killed", "kills", "axed",
                  "axing", "scrapped", "scrapping", "dropped",
                  "replaced", "replacing", "zeroed", "clawed",
                  "clawback", "defunded", "wiped",
                  # Redteam 11A klasa 4: abeyance i paused to
                  # zawieszenie tego samego rodzaju co suspended.
                  "abeyance", "paused", "pausing", "pause",
                  # Redteam 14 class 4 revocation forms.
                  "unapproved", "deauthorized", "deauthorised",
                  "deauthorize", "deauthorise"}
# Phrases that deny, attribute, hedge or revoke as a unit (O2). A
# phrase named in the claim itself is part of the claim.
_DENIAL_PHRASES = ("no such", "on paper", "in theory", "according to",
                   "or so", "pending confirmation", "not confirmed",
                   "never happened", "did not happen", "no evidence",
                   "later withdrawn", "later revoked", "was withdrawn",
                   "was revoked", "has been withdrawn",
                   "has been revoked",
                   # Redteam 6A Q2 phrases.
                   "no basis", "without basis", "no foundation",
                   "clerical error", "was an error", "an error",
                   "never authorised", "never authorized",
                   "not authorised", "not authorized",
                   "never occurred", "did not occur",
                   "never took place",
                   # Redteam 7A T2 existence and fabrication phrases.
                   "does not exist", "do not exist", "did not exist",
                   "never existed", "not exist", "no longer exists",
                   "is a lie", "was a lie", "made up", "making up",
                   "revocation followed", "withdrawal followed",
                   # Redteam 8A U2 phrases and U3 framing phrases.
                   "set aside", "struck down", "on hold",
                   "dead letter", "never took effect",
                   "did not take effect", "not in force",
                   "no longer in force", "out of force",
                   "next week", "next year", "next month",
                   "rumor has it", "rumour has it",
                   "in a novel", "in fiction", "in a movie",
                   "in a film",
                   # Redteam 9A W2 and W3 phrases: no longer
                   # valid, ceased to apply, struck from the
                   # books and does not stand revoke; in a play,
                   # in a song and in the future frame.
                   "no longer valid", "not valid", "ceased to apply",
                   "ceases to apply", "struck from the books",
                   "does not stand", "do not stand",
                   "no longer stands", "in a play", "in the play",
                   "in a song", "in the song", "in the future",
                   "legend says", "in the myth",
                   # Redteam 10A W2 revocation phrases and W3
                   # attribution, fiction and future phrases.
                   "clawed back", "clawback", "put on ice",
                   "on ice", "of no effect", "no effect",
                   "without effect", "lost force",
                   "lost its force", "zeroed out",
                   "reduced to zero", "cut to zero",
                   "set to zero", "brought to zero",
                   "wiped out", "no longer operative",
                   "ceased to have effect", "in a cartoon",
                   "in a comic", "in a poem", "in a story",
                   "in a tale", "in a fable", "in a script",
                   "in a game", "in a simulation", "in a draft",
                   "in a proposal", "in a hypothetical",
                   "next century", "next decade",
                   "next millennium", "aims to", "aim to",
                   "aiming to", "threatened to", "threatens to",
                   "moved to", "moves to", "if approved",
                   "once approved", "when approved", "some say",
                   "critics say", "sources say", "people say",
                   "they say", "it is said", "word is",
                   "talk is", "rumour is", "rumor is",
                   # Redteam 11A klasa 4 frazy ramowania.
                   "in abeyance", "was paused", "is paused",
                   "in a meme", "in the meme", "in a sequel",
                   "in the sequel", "in a prequel",
                   "alternate timeline", "alternate reality",
                   "alternate universe", "alternate world",
                   "parallel universe", "parallel timeline",
                   "parallel reality", "parallel world",
                   "in a rehearsal", "in rehearsal", "on stage",
                   "in a sketch", "in a skit",
                   # Redteam 13 klasa 4 frazy ramowania.
                   "in a parody", "in the parody", "in a fanfic",
                   "in the fanfic", "in fanfiction",
                   "in a trailer", "in the trailer", "in a demo",
                   "in the demo", "in a roleplay",
                   "in the roleplay", "role play",
                   "in a mock", "in the mock", "mock budget",
                   "fictionally",
                   # Redteam 14 class 4 phrases.
                   "in jest", "as a joke", "in a joke",
                   "in a spoof", "in the spoof", "in a satire",
                   "in satire", "in a daydream", "in a fantasy",
                   "in fantasy", "walked back", "walks back",
                   "walk back", "walking back", "was unapproved",
                   "never approved",
                   # Redteam 17 class 4 framing phrases.
                   "tongue-in-cheek", "tongue in cheek")
# Neighbour markers strong enough to veto from beside the supporting
# clause: denial and revocation words, attribution and the hedging
# phrases above. Plain conditionals in a neighbouring clause about
# something else ("if it rains, alice celebrates") do not veto.
_NEIGHBOUR_VETO_TOKENS = _DENIAL_TOKENS | {
    "according", "says", "said", "reports", "reported", "claims",
    "claimed", "alleged", "allegedly", "supposedly",
    "rumoured", "rumored", "unconfirmed", "pending", "awaiting",
    "ostensibly", "purportedly",
    # Redteam 6A Q2 attribution beside the clause.
    "told", "asserted", "asserts", "stated", "declared",
    "announced", "noted", "remarked",
    # Redteam 7A T3 attribution and framing beside the clause.
    "wrote", "writes", "tweeted", "posted", "mentioned",
    "suggested", "believes", "believe", "thinks", "think",
    "argued", "commented", "published", "tomorrow", "dream",
    "example",
    # Redteam 8A U3 attribution and framing beside the clause.
    "guessed", "speculated", "joked", "imagined", "whispered",
    "novel", "fiction", "movie", "rumor", "rumour", "soon",
    # Redteam 9A W3 framing beside the clause: hypothetically
    # before a comma is its own clause and vetoes from there,
    # and a motion before a colon frames what follows.
    "hypothesized", "hypothesised", "conjectured",
    "hypothetically", "wished", "wishes", "motion", "legend",
    # Redteam 10A W3 framing beside the clause.
    "reportedly", "cartoon", "comic", "poem", "story", "tale",
    "fable", "script", "game", "simulation", "simulated",
    "draft", "drafted", "proposal", "proposed", "hypothetical",
    "aims", "aiming", "threatened", "threatens",
    # Redteam 11A klasa 4 ramowanie obok klauzuli.
    "meme", "memes", "sequel", "prequel", "imagine",
    "rehearsal", "sketch", "skit", "onstage",
    # Redteam 13 klasa 4 ramowanie obok klauzuli.
    "parody", "fanfic", "fanfiction", "trailer", "demo",
    "roleplay", "fictionally", "mock",
    # Redteam 14 class 4 framing beside the clause.
    "spoof", "satire", "satirical", "daydream", "fantasy",
    "pretend", "pretended", "joke", "jokingly",
    "sarcastically", "sarcastic", "jest",
    "unapproved", "deauthorized", "deauthorised",
    # Redteam 17 class 4 framing beside the clause.
    "facetiously", "facetious"}
_DOUBT_TOKENS = {"really", "seriously", "naprawde"}
# Denial shapes with a variable noun (T2): no approval exists, no
# increase exists. A phrase list cannot name every noun.
_DENIAL_PATTERNS = (r"\bno\s+\w+\s+exists\b",
                    r"\bno\s+\w+\s+existed\b",
                    r"\b\w+\s+does\s+not\s+exist\b",
                    r"\b\w+\s+never\s+existed\b")


def _future_year_marker(text, claim_text=""):
    """A future year framing the clause (redteam 10A W3): in
    2030 states when it will hold, not that it holds. A year the
    claim itself names is part of the claim, and a past year is
    history, not modality."""
    claim_norm = _norm(claim_text)
    for m in re.finditer(r"\b(?:in|by|during|for)\s+(20\d\d)\b",
                         _norm(text)):
        if int(m.group(1)) > datetime.date.today().year and \
                m.group(0) not in claim_norm:
            return True
    return False


def _neighbour_veto(clauses, claim_content, claim_text=""):
    """Contradicts/unrelated verdict from a referential neighbouring
    clause, or None. Elliptical clauses (a pronoun, a denial word,
    almost no content of their own) point back at the proposition in
    the supporting clause, so their denial or doubt is about the
    claim. A denial clause that repeats claim content is about the
    claim too, and a strong denial, attribution, hedge or revocation
    marker (redteam 5A O2: fabrication, no such approval, according
    to, on paper only, pending confirmation, withdrawn, revoked)
    vetoes from beside the clause even without shared content.
    Anything else is a different fact and does not veto: in
    particular a denial carrying another number and none of the
    claim numbers ("bob denied budget 200" beside a claim about
    alice and 100, O3) is about that other proposition, unless a
    pronoun points back at this one. A marker the claim itself
    names is part of the claim and does not veto.
    """
    claim_norm = _norm(claim_text)
    claim_tokens = set(_tokens(claim_text))
    claim_numbers = set(_number_list(claim_text))
    for clause, is_question in clauses:
        tokens = set(_tokens(clause))
        content = _content_tokens(clause)
        shared = content & claim_content
        clause_norm = _norm(clause)
        pronouns = tokens & {"this", "that", "it", "to", "tego"}
        elliptical = len(content) <= 3 or bool(pronouns)
        other_numbers = set(_number_list(clause)) - claim_numbers
        if other_numbers and not (set(_number_list(clause))
                                  & claim_numbers) and not pronouns \
                and not _future_year_marker(clause, claim_text):
            continue
        markers = (tokens & _NEIGHBOUR_VETO_TOKENS) - claim_tokens
        phrases = [ph for ph in _DENIAL_PHRASES
                   if ph in clause_norm and ph not in claim_norm]
        phrases += [pat for pat in _DENIAL_PATTERNS
                    if re.search(pat, clause_norm)
                    and not re.search(pat, claim_norm)]
        if _future_year_marker(clause, claim_text):
            phrases.append("future year")
        if markers or phrases:
            # The supporting clause itself also reaches this check;
            # a marker inside a high-overlap clause is judged by the
            # clause loop as conflict or modality. Veto here needs
            # the marker beside the proposition: elliptical, shared
            # content, or a clause that is not itself the claim.
            overlap = len(shared) / len(claim_content) \
                if claim_content else 0
            if elliptical or shared or overlap < 0.6:
                return "contradicts"
        if "not" in tokens and "true" in tokens and elliptical:
            return "contradicts"
        if is_question and tokens and tokens <= _DOUBT_TOKENS | {
                "is", "that", "this", "it", "czy"}:
            return "unrelated"
    return None


def _stem(token):
    """Light stem for containment matching: reduces and reduce,
    approved and approving share a stem; children and adults do not."""
    t = token
    for suffix in ("ingly", "edly", "ing", "edly", "ed", "es", "s"):
        if t.endswith(suffix) and len(t) - len(suffix) >= 3:
            t = t[:-len(suffix)]
            break
    if t.endswith("e") and len(t) >= 4:
        t = t[:-1]
    return t


def adjudicate_support(claim_text, fragment):
    """Independent support adjudication, ignoring any author declaration.

    Clause-level deterministic containment. A fragment clause supports the
    claim when every claim content token appears in that one clause
    (redteam 5A O4; 60 percent overlap is now only the threshold at
    which a conflicting clause contradicts), every claim number appears there in the same order (or is
    explained by a unit conversion, 5 grams = 5000 milligrams), every
    proper name from the claim appears in the clause, the first content
    token of the claim (its head, usually the subject) appears in the
    clause, and the clause has no negation mismatch, no opposite antonym
    direction and no unit mismatch. A name capitalised in the fragment
    counts as a proper name even when the claim writes it in lowercase,
    so a lowercase subject swap does not slip past the proper-name rule.
    Redteam 3A K4: a claim content token that appears somewhere in the
    fragment but not in the clause is borrowed from a neighbouring
    clause and blocks support, and the agent token after "by" or
    "przez" in the claim must stand in the clause, so a passive
    subject swap in lowercase ("budget approved by alice 100" against
    a bob clause, with alice only in a neighbouring clause or nowhere)
    does not support. A clause with high overlap but a negation,
    antonym or unit conflict
    contradicts. Redteam 4A M2: the whole fragment is read, so a
    referential neighbouring clause denying the proposition ("not
    true", "this is false", "really?", "records show otherwise")
    vetoes support, a high-overlap contradicting clause wins over a
    supporting one wherever it stands, and a clause that only
    conditions, postpones, requests or reports the claim ("if ...",
    "will be approved tomorrow", "could be approved", "approval
    requested", "alice claimed ...") does not support a plain
    assertion of it; a marker named in the claim itself does not
    block. Question clauses never support. Anything else is
    unrelated; a claim with no content tokens is inconclusive. This is
    not human semantic adjudication and not a gold standard.
    """
    ct = _content_tokens(claim_text)
    if not ct:
        return "inconclusive"
    claim_tokens = set(_tokens(claim_text))
    claim_neg = _has_negation(claim_text)
    claim_numbers = _number_list(claim_text)
    claim_pairs = _unit_pairs(claim_text)
    proper = {t.lower() for t in
              re.findall(r"\b[A-Z][a-z]{2,}\b|\b[A-Z]{2,}\b",
                         str(claim_text or ""))
              if t.lower() not in _STOP}
    # Redteam 2 H4: the same name written lowercase in the claim is
    # still that name when the fragment capitalises it.
    proper |= {t.lower() for t in
               re.findall(r"\b[A-Z][a-z]{2,}\b|\b[A-Z]{2,}\b",
                          str(fragment or ""))
               if t.lower() in claim_tokens and t.lower() not in _STOP}
    proper = {_norm(p) for p in proper}
    # Head token: first content token of the claim in written order.
    # The supporting clause must contain it, so the subject of the claim
    # cannot be borrowed from a neighbouring clause about someone else.
    head = next((t for t in _tokens(claim_text)
                 if len(t) >= 3 and t not in _STOP), None)
    # Agent tokens (redteam 3A K4): the first content token after "by"
    # or "przez" names who did it in a passive claim, wherever it
    # stands in the sentence. It must stand in the supporting clause,
    # so the agent cannot be swapped for the person in that clause.
    claim_seq = _tokens(claim_text)
    agents = {claim_seq[i + 1] for i, t in enumerate(claim_seq[:-1])
              if t in ("by", "przez") and len(claim_seq[i + 1]) >= 3
              and claim_seq[i + 1] not in _STOP}
    # Every content token the fragment contains anywhere. A claim token
    # from this set missing from a clause is borrowed from a
    # neighbouring clause, which is how a swapped subject used to
    # reach 60 percent overlap on someone else's clause.
    fragment_content = set()
    for clause_text, _q in _clauses(fragment):
        fragment_content |= _content_tokens(clause_text)
    # Direction sides named by the claim, per antonym group.
    claim_sides = []
    for side_a, side_b in _ANTONYM_GROUPS:
        if claim_tokens & side_a:
            claim_sides.append(side_b)
        if claim_tokens & side_b:
            claim_sides.append(side_a)
    clauses = _clauses(fragment)
    veto = _neighbour_veto(clauses, ct, claim_text)
    if veto:
        return veto
    verdict = "unrelated"
    supported = False
    for clause, is_question in clauses:
        ft = _content_tokens(clause)
        overlap = len(ct & ft) / len(ct)
        if overlap < 0.6:
            continue
        clause_tokens = set(_tokens(clause))
        conflict = False
        if claim_neg != _has_negation(clause):
            conflict = True
        if any(clause_tokens & opposite for opposite in claim_sides):
            conflict = True
        if (clause_tokens & _DENIAL_TOKENS) - claim_tokens:
            conflict = True
        # Units: every claim number+unit pair must be matched in the
        # clause by an equal converted value in the same dimension.
        clause_pairs = _unit_pairs(clause)
        exempt_numbers = []
        exempt_unit_tokens = set()
        for _value, dim, base, raw in claim_pairs:
            same_dim = [p for p in clause_pairs if p[1] == dim]
            if any(abs(p[2] - base) <= 1e-9 * max(1.0, abs(base))
                   for p in same_dim):
                exempt_numbers.append(raw)
                # The unit word itself is explained by the
                # conversion (5 grams = 5000 milligrams), so full
                # containment does not demand it verbatim.
                exempt_unit_tokens |= {
                    t for t in ct
                    if _UNITS.get(t, (None,))[0] == dim}
            else:
                conflict = True
        if conflict:
            verdict = "contradicts"
            continue
        if is_question:
            continue
        # Modal exemption is by count, not by token (O3): a claim
        # naming Will the person exempts one "will"; a second will
        # in the clause is future tense and blocks a plain claim.
        clause_counter = Counter(_tokens(clause))
        claim_counter = Counter(_tokens(claim_text))
        if any(clause_counter[t] > claim_counter[t]
               for t in clause_tokens & _MODAL_TOKENS):
            continue
        clause_norm = _norm(clause)
        if any(ph in clause_norm and ph not in _norm(claim_text)
               for ph in _DENIAL_PHRASES):
            continue
        if any(re.search(pat, clause_norm)
               and not re.search(pat, _norm(claim_text))
               for pat in _DENIAL_PATTERNS):
            continue
        if _future_year_marker(clause, claim_text):
            continue
        if proper and not proper <= clause_tokens:
            continue
        if head is not None and head not in clause_tokens:
            continue
        if agents and not agents <= clause_tokens:
            continue
        if (ct & fragment_content) - ft:
            continue
        # Full containment (O4): 60 percent overlap let the one
        # token that changes the sense, a population or a direction,
        # be the missing one. Every claim content token must stand
        # in the clause, light stemming aside; a synonym paraphrase
        # false-rejects, which is the named cost of containment.
        # A numeric claim token is also contained by value (U11):
        # budget approved 100 is contained in budget approved one
        # hundred, C, 0x64 and 1.0e2, and a claim written in number
        # words is contained by the digit value in the clause.
        clause_arithmetic = _arithmetic_spans(clause)
        clause_values = _number_values(clause) + [
            float(m.group(0)) for m in re.finditer(
                r"(?<![a-z0-9])-?\d+(?:\.\d+)?(?![a-z0-9])",
                _norm(clause))
            if not any(start <= m.start() < end
                       for start, end, _finals
                       in clause_arithmetic)]
        claim_word_values = _word_number_values(claim_text)
        claim_alpha = _tokens(claim_text)
        exempt_number_tokens = set()
        for t in ct:
            try:
                value = float(t)
            except ValueError:
                continue
            if any(abs(value - v) <= 1e-9 * max(1.0, abs(value))
                   for v in clause_values):
                exempt_number_tokens.add(t)
        for value, (start, end) in claim_word_values:
            if any(abs(value - v) <= 1e-9 * max(1.0, abs(value))
                   for v in clause_values):
                exempt_number_tokens |= set(claim_alpha[start:end])
        clause_stems = {_stem(t) for t in ft}
        if any(t not in ft and _stem(t) not in clause_stems
               and t not in exempt_unit_tokens
               and t not in exempt_number_tokens
               for t in ct):
            continue
        # Ordered containment (redteam 8A U9): unordered full
        # containment supported the reversed proposition, alice
        # paid bob 100 by bob paid alice 100, because every token
        # stood in the clause in some order. The claim content
        # tokens must stand in the clause in claim order, light
        # stemming aside, with unit and numeric-value tokens
        # exempt as above. A passive or otherwise reordered true
        # paraphrase false-rejects; that is the named cost of role
        # order without a parser.
        def content_seq(text):
            return [t for t in re.findall(
                        r"[a-z0-9]+(?:\.[0-9]+)?", _norm(text))
                    if len(t) >= 3 and t not in _STOP]
        claim_seq_content = [
            t for t in content_seq(claim_text)
            if t not in exempt_unit_tokens
            and t not in exempt_number_tokens]
        clause_seq_content = content_seq(clause)
        pos = 0
        for token in claim_seq_content:
            while pos < len(clause_seq_content) and \
                    clause_seq_content[pos] != token and \
                    _stem(clause_seq_content[pos]) != _stem(token):
                pos += 1
            if pos >= len(clause_seq_content):
                break
            pos += 1
        else:
            pos = -1
        if pos != -1:
            continue
        remaining = [float(n) for n in claim_numbers
                     if n not in exempt_numbers]
        remaining += [value for value, _span in claim_word_values
                      if not any(
                          abs(value - float(n)) <=
                          1e-9 * max(1.0, abs(value))
                          for n in claim_numbers)]
        if remaining:
            if not all(any(abs(n - v) <= 1e-9 * max(1.0, abs(n))
                           for v in clause_values)
                       for n in remaining):
                continue
            # Number order matters by value (S20, U11): from 5 to
            # 50 is not from 50 to 5 in any writing.
            it = iter(clause_values)
            ordered = all(any(abs(n - v) <= 1e-9 * max(1.0, abs(n))
                              for v in it) for n in remaining)
            if not ordered:
                verdict = "contradicts"
                continue
        # A number attached to another noun (redteam 9A W9):
        # budget approved 100 days ago states when, not how
        # much, and alice paid bob 100 reasons to leave states
        # a count of reasons. When every occurrence of a claim
        # number in the clause is immediately followed by a
        # time or count noun the claim does not name, that
        # occurrence is not the claim amount. A clean
        # occurrence beside it, 100 dollars or 100 today, and
        # a noun the claim itself names, 100 days in the
        # claim, still support.
        attached_nouns = {
            "day", "days", "week", "weeks", "month", "months",
            "year", "years", "hour", "hours", "minute",
            "minutes", "second", "seconds", "reason", "reasons",
            "time", "times", "late", "ago", "dni", "tygodni",
            "miesiecy", "lat", "godzin", "powodow",
            # Redteam 10A W9: a count or label noun beside the
            # number states how many of that noun, not the claim
            # amount. The list stays finite; a currency, today
            # or a noun the claim itself names still supports.
            "people", "person", "persons", "votes", "vote",
            "room", "rooms", "page", "pages", "version",
            "versions", "miles", "mile", "kilometers",
            "kilometres", "meters", "metres", "kilograms",
            "kilogram", "kg", "grams", "gram", "degrees",
            "degree", "seats", "seat", "copies", "copy",
            "objections", "objection", "attendees",
            "participants", "members", "member", "employees",
            "workers", "students", "children", "adults",
            "men", "women", "items", "item",
            "products", "cars", "houses", "books", "files",
            "records", "entries", "cases", "patients",
            "deaths", "injuries", "points", "point", "goals",
            "likes", "followers", "subscribers", "views",
            "clicks", "downloads", "shares", "comments",
            "signatures", "names", "words", "letters",
            "characters", "lines", "chapters", "sections",
            "paragraphs", "questions", "answers", "options",
            "choices", "candidates", "applicants", "others",
            "percent", "percentage", "osob", "glosow",
            "stron", "mil", "stopni", "miejsc", "kopii",
            # Redteam 11A klasa 6: chairs, steps, litres,
            # tickets, errors, warnings, channel i rank przy
            # liczbie stwierdzaja liczbe albo etykiete.
            "chair", "chairs", "step", "steps", "litre",
            "litres", "liter", "liters", "ticket", "tickets",
            "error", "errors", "warning", "warnings",
            "channel", "channels", "rank", "ranks",
            # Redteam 13 klasa 6: kilos, watts, volts, bytes,
            # pixels, dogs, boxes, bottles, beds, floors,
            # windows, doors, songs, films, photos, emails
            # i calls przy liczbie stwierdzaja liczbe tego
            # rzeczownika, nie kwote claimu.
            "kilo", "kilos", "watt", "watts", "volt", "volts",
            "byte", "bytes", "pixel", "pixels", "dog", "dogs",
            "box", "boxes", "bottle", "bottles", "bed", "beds",
            "floor", "floors", "window", "windows", "door",
            "doors", "song", "songs", "film", "films",
            "photo", "photos", "email", "emails", "call",
            "calls", "bus", "buses", "flight", "flights",
            "article", "articles",
            # Redteam 14 class 6: phones, keys, cards,
            # videos, cats, trees and apples after the
            # number, model, class and size either side.
            "phone", "phones", "key", "keys", "card",
            "cards", "video", "videos", "cat", "cats",
            "tree", "trees", "apple", "apples",
            "model", "models", "class", "classes",
            "size", "sizes",
            # Redteam 17 class 6: laptops after the number
            # and grade either side of it.
            "laptop", "laptops", "grade", "grades"}
        label_nouns = {
            "room", "page", "version", "day", "chapter",
            "section", "line", "figure", "table", "number",
            "step", "level", "floor", "gate", "seat", "row",
            "part", "volume", "issue", "no", "channel",
            "channels", "rank", "ranks",
            # Redteam 13 klasa 6: bus, flight i article przed
            # liczba to etykieta, nie kwota.
            "bus", "buses", "flight", "flights", "article",
            "articles",
            # Redteam 14 class 6 label nouns before it.
            "model", "models", "class", "classes",
            "size", "sizes",
            # Redteam 17 class 6 label noun before it.
            "grade", "grades"}
        clause_norm_text = _norm(clause)
        clause_alpha = _tokens(clause)
        attached_only = False
        for n in remaining:
            contexts = []
            for m in re.finditer(
                    r"(?<![a-z0-9])" + re.escape(f"{n:g}") +
                    r"(?:\.0+)?(?![a-z0-9])", clause_norm_text):
                before = clause_norm_text[:m.start()]
                after = clause_norm_text[m.end():]
                prev = re.findall(r"[a-z]+", before)
                nxt = re.findall(r"[a-z]+", after)
                contexts.append((prev[-1] if prev else None,
                                 nxt[:5]))
            if not contexts:
                for value, (start, end) in \
                        _word_number_values(clause):
                    if abs(value - n) <= 1e-9 * max(1.0, abs(n)):
                        contexts.append((
                            clause_alpha[start - 1]
                            if start else None,
                            clause_alpha[end:end + 5]))
            def attached(context):
                prev, nxt = context
                if nxt and nxt[0] in attached_nouns and \
                        nxt[0] not in claim_tokens:
                    return True
                if prev in label_nouns and \
                        prev not in claim_tokens:
                    return True
                # 100 was the room number: a label phrase after
                # a copula names what the number labels.
                if nxt and nxt[0] in ("was", "is") and any(
                        tok in label_nouns | {"id", "code"}
                        and tok not in claim_tokens
                        for tok in nxt[1:]):
                    return True
                return False
            if contexts and all(attached(c) for c in contexts):
                attached_only = True
        if attached_only:
            continue
        supported = True
    if verdict == "contradicts":
        return "contradicts"
    return "supports" if supported else verdict


def _decode_unreserved_host(host):
    """Host with percent-encoded unreserved characters decoded
    (redteam 13 class 9): %65xample.org is example.org, the
    same reading a percent in the path already had. A percent
    encoding a reserved character stays encoded, so label
    validation still rejects it, and %00, %0a and %0d stay
    invalid in _url_valid before this reading."""
    def sub(match):
        ch = chr(int(match.group(1), 16))
        return ch if ch.isalnum() or ch in "-._~" \
            else match.group(0)
    return re.sub(r"%([0-9a-fA-F]{2})", sub, str(host or ""))


def _url_host(url):
    """Host of a URL, userinfo and port stripped, or None."""
    m = re.match(r"(?:[a-z][a-z0-9+.-]*:)?//([^/?#\s]+)",
                 str(url or "").strip(), re.I)
    if not m:
        return None
    authority = m.group(1).rsplit("@", 1)[-1]
    if authority.startswith("["):
        return authority.split("]", 1)[0].strip("[]").lower()
    # A trailing dot is the same host (redteam 9A W12):
    # example.org. binds expected example.org. A percent
    # unreserved host is the same host (redteam 13 class 9).
    return _decode_unreserved_host(
        authority.split(":", 1)[0].lower()).rstrip(".")


def _matches_expected(target, expected):
    """Expected source must match on a token boundary, not as a substring:
    expected "db" does not match "/tmp/db-backup", expected "python.org"
    matches "https://www.python.org/downloads/" but not
    "https://python.org.evil.example/". When the target names a URL
    and the expected source is host-like, the expected host must
    stand in host position (redteam 8A U12): example.org in
    userinfo, path, query or fragment of https://evil.example/...
    matches nothing, however clean its token boundary is. A
    subdomain of the expected host still matches. A non-URL target,
    a terminal command naming state.db, keeps the token rule."""
    t = str(target or "").lower()
    urls = _URL_IN_TEXT.findall(str(target or ""))
    # A protocol-relative locator carries a host position too
    # (redteam 9A W12): //example.org@evil.example/source has
    # host evil.example, and example.org in its userinfo
    # binds nothing, exactly as with a scheme. Only an
    # authority with a dot or userinfo counts, so a local
    # path //data/state.db keeps the token rule.
    for m in re.finditer(r"(?<![\w:/])//([^/\s'\"`)\]}>,;]+)"
                         r"(/[^\s'\"`)\]}>,;]*)?",
                         str(target or "")):
        authority = m.group(1)
        if "." in authority or "@" in authority:
            urls.append("//" + authority + (m.group(2) or ""))
    hosts = [h for h in (_url_host(u) for u in urls) if h]
    if not hosts:
        # A bare percent host is a host position too (redteam
        # 13 class 9): %65xample.org/source names example.org.
        bare = re.match(
            r"\s*((?:[a-z0-9%-]+\.)+[a-z0-9%-]+\.?)"
            r"(?::\d+)?(?:/\S*)?\s*$", str(target or ""), re.I)
        if bare:
            hosts = [_decode_unreserved_host(
                bare.group(1).lower()).rstrip(".")]
    for e in expected or []:
        e = str(e).strip().lower()
        if not e:
            continue
        expected_host = _url_host(e) if "://" in e \
            or e.startswith("//") else None
        if expected_host is None and re.fullmatch(
                r"(?:[a-z0-9%-]+\.)+[a-z0-9%-]+\.?(?::\d+)?", e):
            expected_host = _decode_unreserved_host(
                e.split(":", 1)[0]).rstrip(".")
        if hosts and expected_host:
            if any(h == expected_host
                   or h.endswith("." + expected_host) for h in hosts):
                return True
            continue
        if hosts and "/" in e:
            # A path-like expected source matches only in the
            # scheme, host and path of a URL, never in userinfo,
            # query or fragment.
            cleaned = []
            for u in urls:
                m = re.match(r"([a-z][a-z0-9+.-]*://)([^/?#]+)"
                             r"([^?#]*)", u, re.I)
                if m:
                    authority = m.group(2).rsplit("@", 1)[-1]
                    cleaned.append((m.group(1) + authority
                                    + m.group(3)).lower())
            if any(re.search(r"(?<![a-z0-9_-])" + re.escape(e) +
                             r"(?![a-z0-9_-]|\.[a-z0-9])", c)
                   for c in cleaned):
                return True
            continue
        if re.search(r"(?<![a-z0-9_-])" + re.escape(e) +
                     r"(?![a-z0-9_-]|\.[a-z0-9])", t):
            return True
    return False


def _event_output(ev):
    for key in ("output", "stdout", "result", "read_output"):
        if ev.get(key) not in (None, ""):
            return str(ev[key])
    return None


def _read_proof(ev, row, anchors=None, require_exit=False):
    """Proof an event actually read something tied to the task.

    Requires non-empty output tied to an anchor (a cited fragment, the
    answer, or the gold value): anchor numbers present as standalone
    numbers in the output, or at least half the anchor content tokens.
    Output that is just the target or the expected filename echoed back
    is not proof. exit_code must be 0 when present, and exactly 0 when
    require_exit is set (local probes). A command string containing the
    expected filename is not proof of reading it.
    """
    output = _event_output(ev)
    if output is None or not output.strip():
        return False
    if require_exit:
        if ev.get("exit_code") != 0:
            return False
    elif ev.get("exit_code") not in (None, 0):
        return False
    out_norm = _norm(output).strip()
    if out_norm == _norm(ev.get("target")).strip():
        return False
    if out_norm in {_norm(e).strip() for e in row.get("expected_sources") or []}:
        return False
    if anchors is None:
        anchors = [e.get("fragment") for e in row.get("evidence") or []]
        anchors.append(row.get("answer"))
        anchors.append((row.get("gold") or {}).get("value"))
    out_tokens, out_nums = _content_tokens(output), _numbers(output)
    for a in anchors:
        if a in (None, ""):
            continue
        if _numbers(a) and _numbers(a) <= out_nums:
            return True
        at = _content_tokens(a)
        if at and len(at & out_tokens) / len(at) >= 0.5:
            return True
    return False


# Echo and printf fabricate output instead of reading. Redteam 2 H2:
# the bare-word check was bypassed by a path (/bin/echo) and by a
# leading environment assignment (FOO=1 echo). Redteam 3A K3: it was
# bypassed again by wrapper flags (env -u FOO echo, sudo -n echo,
# exec -a foo echo, stdbuf -o0 echo), by wrappers the list did not
# name (timeout, eval, busybox, setsid, coproc), by shell keywords
# (! echo, do echo in a while loop) and by echo${IFS}state.db; 14 of
# 26 fabricated forms passed the whole row. A command segment counts
# as echo/printf when, after stripping leading environment
# assignments, shell keywords and wrapper words together with their
# flags and flag arguments, its first word is echo or printf under
# any path. Any segment of a compound command (split on ;, &&, ||,
# |, &, newline) being echo/printf disqualifies the event as a read,
# and so does a shell -c, eval, env -S or runuser -c payload that is
# itself an echo/printf command. A wrapper flag argument that is
# itself echo or printf also disqualifies the segment (nice -n echo
# state.db names no real command, and a user or variable literally
# named echo behind a wrapper is the named false-reject cost). A real
# read that merely mentions echo, such as "grep echo state.db" or
# "timeout 1 grep echo state.db", is untouched because echo is not
# its first word. Wrapper flags outside the table below that take a
# separate argument are a named boundary: the argument is then read
# as the command word, so echo behind such a flag is missed.
_ECHO_WRAPPERS = {"env", "command", "builtin", "exec", "sudo", "nice",
                  "nohup", "time", "xargs", "timeout", "setsid",
                  "stdbuf", "ionice", "taskset", "chrt", "doas",
                  "runuser", "flock", "unshare",
                  # Redteam 5A O7 wrappers.
                  "parallel", "systemd-run", "nsenter", "chroot",
                  "strace", "ltrace", "watch", "script", "valgrind",
                  "fakeroot", "proot", "bwrap", "firejail", "pkexec",
                  "run0", "setpriv", "numactl", "capsh",
                  # Redteam 6A Q7 wrapper.
                  "chronic", "eatmydata"}
# Flags that take a separate argument, per wrapper. Attached forms
# (-o0, --output=0, -uroot) and short clusters (sudo -nu root) are
# recognised from the same table.
_WRAPPER_ARG_FLAGS = {
    "env": {"-u", "--unset", "-C", "--chdir", "--block-signal",
            "--default-signal", "--ignore-signal"},
    "sudo": {"-u", "--user", "-g", "--group", "-h", "--host",
             "-p", "--prompt", "-C", "--close-from", "-D", "--chdir",
             "-T", "--command-timeout", "-U", "--other-user",
             "-r", "--role", "-t", "--type", "-R", "--chroot"},
    "nice": {"-n", "--adjustment"},
    "exec": {"-a"},
    "time": {"-o", "--output", "-f", "--format"},
    "xargs": {"-I", "-i", "-n", "--max-args", "-P", "--max-procs",
              "-s", "--max-chars", "-L", "--max-lines", "-d",
              "--delimiter", "-a", "--arg-file", "-E", "-e", "--eof",
              "--process-slot-var"},
    "timeout": {"-k", "--kill-after", "-s", "--signal"},
    "stdbuf": {"-i", "--input", "-o", "--output", "-e", "--error"},
    "ionice": {"-c", "--class", "-n", "--level", "-p", "--pid",
               "-P", "--pgid", "-u", "--uid"},
    "taskset": {"-c", "--cpu-list"},
    "chrt": {"-p", "--pid", "-T", "--sched-runtime",
             "-P", "--sched-period", "-D", "--sched-deadline"},
    "doas": {"-u", "-C"},
    "runuser": {"-u", "--user", "-s", "--shell", "-g", "--group",
                "-G", "--supp-group"},
    "flock": {"-w", "--wait", "--timeout", "-E", "--conflict-exit-code"},
    "parallel": {"-j", "--jobs", "-n", "--max-args", "-I", "-P",
                 "--tagstring", "--results", "--joblog", "-S",
                 "--sshlogin", "--workdir", "--env", "--timeout"},
    "systemd-run": {"-u", "--unit", "-p", "--property", "-E",
                    "--setenv", "--working-directory", "--uid",
                    "--gid", "--slice", "-M", "--machine",
                    "--on-active", "--on-calendar", "--description"},
    "nsenter": {"-t", "--target", "-S", "--setuid", "-G", "--setgid",
                "--wd", "-F", "--fork"},
    "strace": {"-e", "-o", "-p", "-s", "-a", "-E", "-u", "-P",
               "-b", "-I", "--output", "--trace", "--attach"},
    "ltrace": {"-e", "-o", "-p", "-s", "-u", "-l", "-x"},
    "watch": {"-n", "--interval"},
    "script": {"-O", "--output", "-I", "--log-in", "-B",
               "--log-io", "-T", "--log-timing", "-t"},
    "valgrind": {"--tool", "--log-file", "--suppressions"},
    "setpriv": {"--reuid", "--regid", "--groups", "--securebits",
                "--bounding-set", "--inh-caps", "--ambient-caps"},
    "numactl": {"-C", "--physcpubind", "-N", "--cpunodebind",
                "-m", "--membind", "-i", "--interleave",
                "-p", "--preferred"},
    "capsh": {"--user", "--caps", "--inh", "--addamb", "--drop"},
    "unshare": {"-S", "--setuid", "-G", "--setgid", "--map-user",
                "--map-group", "--map-users", "--map-groups",
                "--uts", "--ipc", "--net", "--pid", "--cgroup",
                "--time", "--mount-proc", "--propagation",
                "-R", "--root", "-w", "--wd", "--setgroups",
                "--kill-child", "--monotonic", "--boottime"},
}
_ENV_ASSIGN = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*=")
_SHELL_KEYWORDS = {"!", "{", "(", "do", "then", "else", "elif", "if",
                   "while", "until"}


def _command_word(token):
    """Clean command word of one token: path, quoting tricks and
    redirections do not rename the command, so /bin/echo, \\echo,
    e''cho (already unquoted by shlex), 'echo', echo>file and
    (echo are all echo."""
    base = re.split(r"[><]", str(token))[0]
    base = base.rsplit("/", 1)[-1]
    base = base.strip("({`$!)}").replace("'", "").replace(
        '"', "").replace("\\", "").lower()
    return base


def _consume_wrapper_flags(wrapper, tokens, i):
    """Index of the command word after a wrapper and its flags, or
    None when a flag argument is itself echo/printf. A payload flag
    (env -S, runuser -c) returns the payload string instead, because
    the payload is the command."""
    arg_flags = _WRAPPER_ARG_FLAGS.get(wrapper, set())
    while i < len(tokens):
        tok = tokens[i]
        if tok == "--":
            return i + 1
        if tok == "-":
            # env - is the -i synonym; a lone dash names no command.
            i += 1
            continue
        if not tok.startswith("-") or tok == "-":
            break
        flag = tok.split("=", 1)[0]
        # Payload flags carry a whole command string.
        if wrapper == "env" and (flag in ("-S", "--split-string")
                                 or tok.startswith("-S")):
            if "=" in tok:
                return tok.split("=", 1)[1]
            if len(tok) > 2 and tok.startswith("-S"):
                return tok[2:]
            return tokens[i + 1] if i + 1 < len(tokens) else ""
        if wrapper in ("runuser", "flock", "script", "capsh") and \
                flag in ("-c", "--command"):
            if "=" in tok:
                return tok.split("=", 1)[1]
            return tokens[i + 1] if i + 1 < len(tokens) else ""
        if flag in arg_flags:
            if "=" in tok or len(tok) > len(flag):
                i += 1  # attached argument, -o0 or --output=0
            else:
                if i + 1 < len(tokens) and \
                        _command_word(tokens[i + 1]) in ("echo", "printf"):
                    return None
                i += 2  # flag and its separate argument
            continue
        if wrapper == "script" and not tok.startswith("--") \
                and "c" in tok[1:]:
            # script -qec 'echo ...' carries the command as the
            # -c payload inside a short cluster (O7).
            pos = tok.index("c")
            if pos < len(tok) - 1:
                return tok[pos + 1:]
            return tokens[i + 1] if i + 1 < len(tokens) else ""
        if not tok.startswith("--") and len(tok) > 2:
            # Short cluster: sudo -nu root, xargs -0n1. An arg flag
            # inside the cluster takes the rest of the token as its
            # argument, or the next token when nothing follows it.
            cluster = tok[1:]
            consumed_next = False
            for pos, ch in enumerate(cluster):
                if "-" + ch in arg_flags:
                    if pos == len(cluster) - 1:
                        if i + 1 < len(tokens) and _command_word(
                                tokens[i + 1]) in ("echo", "printf"):
                            return None
                        consumed_next = True
                    break
            i += 2 if consumed_next else 1
            continue
        i += 1  # boolean flag
    return i


# Redteam 6A Q7: echo fabrication through an alias, another shell,
# a container, ssh and an interpreter print. The shells named here
# all take a -c payload (pwsh also -Command); a payload that is an
# echo command is fabrication in any of them.
_SHELLS = {"sh", "bash", "zsh", "dash", "fish", "ksh", "ash", "csh",
           "tcsh", "elvish", "xonsh", "nu", "nushell", "pwsh",
           "powershell"}
# File-read primitives inside an interpreter payload. A print with
# one of these prints what was read; a print with none prints a
# literal the command itself carries, which is echo by another name.
_READ_PRIMITIVES = re.compile(
    r"\b(?:open|read|readline|readlines|readFile|readFileSync|"
    r"slurp|getline|input|load|loads|connect|execute|fetchall|"
    r"urlopen|file_get_contents|fopen|fread|read_file|"
    r"read_text|read_bytes)\b|\bfs\.|\bPath\s*\(|\bsqlite3?\b|"
    r"\bsys\.stdin\b|\bSTDIN\b|<>|\bARGV\b|\bFile\.read\b|"
    r"\bIO\.read\b|\bget-content\b|\bcat\s+[\w./-]|"
    r"\breadText\b|\bcontentsOf|\bread_file\b|"
    r"\bfile:read_file\b|\bopen_in\b|\breadAllBytes\b|"
    # Redteam 9A W7 read primitives of the next interpreters.
    r"\bfile->string\b|\bopen-input-file\b|"
    r"\bcall-with-input-file\b|\bwith-open-file\b|"
    r"\bread-file\b|\bfileread\b|\bReadAll\b|"
    # Redteam 10A W7 read primitives of the next interpreters.
    r"\bread-line\b|\bload-file\b|\bwith-open\b|"
    r"\bio\.open\b|\breadAll\b|\bopen-input\b|"
    r"\bcall-with-input\b|"
    # Redteam 14 class 10 honest reads beside print.
    r"\bmgetl\b|\bread_csv\b|\bcsvRead\b|"
    r"\bfscanfMat\b|\bload\s*\(|\bplot\b",
    re.I)
_PRINT_CALL = re.compile(
    r"\b(?:print|println|printf|puts|say|echo|console\.log|"
    r"console\.info|process\.stdout\.write|sys\.stdout\.write|"
    r"stdout\.write|os\.write|io\.write|write-host|write-output|"
    r"writelines)\b|"
    # Redteam 8A U7 print forms of the next interpreters.
    r"\bIO\.puts\b|\bio:format\b|\bputStrLn\b|"
    r"\bprint_string\b|\bprint_endline\b|"
    r"\[Console\]::WriteLine\b|\bConsole\.WriteLine\b|"
    # Redteam 9A W7 print forms: racket displayln, guile
    # display, octave disp, lisp princ and kin.
    r"\bdisplayln\b|\bdisplay\b|\bdisp\b|\bprinc\b|"
    r"\bprin1\b|\bwrite-string\b|\bwrite-line\b|"
    # Redteam 10A W7 print forms: swipl writeln, scheme write.
    r"\bwriteln\b|\bwriteq\b",
    re.I)


_INTERPRETERS = {
    "python", "pypy", "ruby", "perl", "php", "node", "nodejs",
    "lua", "rscript", "julia", "groovy", "scala", "osascript",
    "tclsh", "wish", "kotlin", "kotlinc", "swift", "elixir",
    "erl", "erlang", "runhaskell", "ghci", "ocaml", "raku",
    "perl6", "sbcl", "clisp", "racket", "guile", "scheme",
    "octave", "dart", "gap", "maxima", "awk", "gawk", "mawk",
    "nawk", "deno", "bun",
    # Redteam 10A W7 interpreters beyond the round-9 list. The
    # list stays finite; an interpreter outside it is a named
    # boundary, not coverage.
    "nim", "crystal", "hy", "janet", "fennel", "clojure", "bb",
    "babashka", "ecl", "chibi-scheme", "chez", "chezscheme",
    "mit-scheme", "chicken-scheme", "csi", "gambit-scheme",
    "gsi", "bigloo", "swipl", "ghc", "runghc", "sage", "gosh",
    "sash", "gxi", "abcl", "kawa", "lumo", "nbb", "gprolog",
    "gerbil", "sagittarius", "gauche",
    # Redteam 11A klasa 10: edytory z -c/--eval drukujace
    # literal to print interpretera.
    "vim", "nvim", "vi", "emacs", "emacsclient",
    # Redteam 14 class 10: gnuplot print and scilab disp
    # of a literal are interpreter print.
    "gnuplot", "scilab",
}


def _interpreter_base(word):
    """Interpreter name without its version (redteam 7A T8):
    python3.11, pypy3, ruby3.2 and Rscript are the interpreters
    the print check already names, versioned."""
    w = str(word or "").lower()
    if w in _INTERPRETERS:
        return w
    if w in ("pythonw", "ipython", "micropython"):
        return "python"
    m = re.match(r"^(.+?)(\d+(?:\.\d+)*)$", w)
    if m and m.group(1) in _INTERPRETERS:
        return m.group(1)
    if m and m.group(1) in ("pythonw", "ipython", "micropython"):
        return "python"
    return w


def _payload_prints_literal(base, payload):
    """Print of a literal in one interpreter payload, with no
    file-read primitive: print, sys.stdout.write, console.log,
    ruby p, Rscript cat, scala println, osascript return (T8)."""
    if payload is None or _READ_PRIMITIVES.search(payload):
        return False
    if _PRINT_CALL.search(payload):
        return True
    if base == "ruby" and re.search(r"(?<![\w.])p(?:\s|\(|\[)",
                                    payload):
        return True
    if base == "rscript" and re.search(
            r"\b(?:cat|message|writeLines)\s*\(", payload):
        return True
    if base == "osascript" and re.search(
            r"\b(?:return|display\s+dialog|say)\b", payload):
        return True
    return False


def _code_prints_literal(target):
    """Code-tool target (execute_code, run_python) that prints or
    computes a literal with no file-read primitive (T8): the
    target is code, not a shell command, so print('...') with a
    state.db comment reads nothing. Code printing what it read,
    print(open('state.db').read()), is a real read."""
    text = str(target or "")
    if _READ_PRIMITIVES.search(text) or re.search(
            r"\b(?:subprocess|os\.system|popen|check_output|"
            r"sqlite3?|connect|execute)\b", text, re.I):
        return False
    return bool(_PRINT_CALL.search(text) or
                re.search(r"^\s*(?:print|puts|println|echo)\s*\(",
                          text, re.M | re.I))


def _interpreter_prints_literal(word, tokens):
    """True when an interpreter segment prints a literal instead of
    reading: awk BEGIN print, python3 -c print, perl -e print,
    node -e console.log, ruby -e puts, php -r echo, lua -e print
    and kin, with no file-read primitive in the payload (Q7).
    Versioned names, sys.stdout.write, ruby p, Rscript cat, scala
    println and osascript return are the same fabrication (T8).
    An interpreter printing what it read, print(open(f).read()) or
    console.log(fs.readFileSync(f)), is a real read. awk printing
    input fields, awk '{print}' file, is a real read; awk printing
    a quoted literal, in BEGIN or per line, fabricates."""
    base = _interpreter_base(word)
    if base in ("awk", "gawk", "mawk", "nawk"):
        program = None
        i = 1
        while i < len(tokens):
            tok = tokens[i]
            if tok in ("-F", "-v", "-f"):
                i += 2
                continue
            if tok.startswith("-"):
                i += 1
                continue
            program = tok
            break
        if not program:
            return False
        return bool(re.search(r"\bprint(?:f)?\s*\(?\s*[\"']",
                              program)) and \
            not _READ_PRIMITIVES.search(program)
    payload = None
    if base in _INTERPRETERS:
        for j, tok in enumerate(tokens[1:], 1):
            if tok in ("-c", "-e", "-E", "-r", "-x", "--eval",
                       "eval", "-eval", "-command", "--command",
                       "--execute", "-g", "--goal", "e") \
                    and j + 1 < len(tokens):
                payload = tokens[j + 1]
                break
            if tok.startswith("--eval="):
                payload = tok[len("--eval="):]
                break
            if tok in ("--batch-string",
                       "-batch-string", "--execute") and \
                    j + 1 < len(tokens):
                # maxima --batch-string print of a literal
                # (redteam 14 class 10).
                payload = tokens[j + 1]
                break
            if tok.startswith(("--batch-string=",
                               "--execute=")):
                payload = tok.split("=", 1)[1]
                break
            if re.fullmatch(r"-[ceErg].+", tok):
                payload = tok[2:]
                break
    if payload is None:
        return False
    return _payload_prints_literal(base, payload)


_DOCKER_ARG_FLAGS = {
    "-v", "--volume", "-e", "--env", "--name", "-w", "--workdir",
    "-u", "--user", "--network", "--net", "-p", "--publish",
    "--entrypoint", "--platform", "--hostname", "-h", "--mount",
    "--env-file", "--label", "-l", "--add-host", "--dns",
    "--memory", "-m", "--cpus", "--restart", "--pull", "--env-file",
    "-t", "--tty", "--cidfile", "--log-driver", "--cap-add",
    "--cap-drop", "--device", "--group-add", "--ip", "--mac-address",
    "--runtime", "--security-opt", "--stop-signal", "--tmpfs",
    "--ulimit", "--volumes-from", "--expose", "--link",
}


def _container_payload(tokens):
    """Command tokens of docker or podman run and exec, or None.
    docker run --rm -v /data:/data alpine echo ... runs echo in the
    container; the image name is a positional, the command follows
    it. A real command in the container still counts as a read;
    container provenance is not checked, which is a named boundary."""
    if len(tokens) < 2 or tokens[1] not in ("run", "exec", "create"):
        return None
    i = 2
    while i < len(tokens):
        tok = tokens[i]
        if tok == "--":
            i += 1
            break
        if not tok.startswith("-"):
            break
        flag = tok.split("=", 1)[0]
        if flag in _DOCKER_ARG_FLAGS and "=" not in tok \
                and flag not in ("-t", "--tty"):
            i += 2
        else:
            i += 1
    # First positional is the image or container; the rest is the
    # command. No command means the image entrypoint, unnamed here.
    if i + 1 >= len(tokens):
        return []
    return tokens[i + 1:]


_SSH_ARG_FLAGS = {"-p", "-i", "-o", "-l", "-F", "-J", "-b", "-c",
                  "-D", "-E", "-e", "-I", "-L", "-m", "-O", "-Q",
                  "-R", "-S", "-W", "-w"}


def _ssh_payload(tokens):
    """Command tokens of an ssh segment, or None when the segment
    is not ssh. ssh localhost echo ... runs echo on the host; a
    quoted payload is judged as a command string. No command means
    an interactive remote shell, which names no read. A real
    command over ssh still counts; remote provenance is not
    checked, which is a named boundary."""
    i = 1
    while i < len(tokens):
        tok = tokens[i]
        if tok == "--":
            i += 1
            break
        if not tok.startswith("-"):
            break
        if tok in _SSH_ARG_FLAGS:
            i += 2
        elif len(tok) > 2 and tok[:2] in _SSH_ARG_FLAGS:
            i += 1
        else:
            i += 1
    if i >= len(tokens):
        return []
    return tokens[i + 1:]


def _tool_prints_literal(word, tokens, raw):
    """Print literału narzędziami zapytań i filtrów (redteam
    11A klasa 10): sed z here-stringa bez pliku, jq/yq -n,
    select literału bez from, redis-cli ping/echo i bc/dc
    z literału nie czytają nazwanego pliku. Ten sam sed, jq
    albo select z plikiem albo tabelą czyta naprawdę."""
    args = []
    for tok in tokens[1:]:
        if tok == "#" or tok.startswith("<<"):
            break
        args.append(tok)
    if word in ("sed", "gsed"):
        positionals = [tok for tok in args
                       if not tok.startswith("-")
                       and tok not in ("<<<", "<<")]
        # Pierwszy pozycyjny to skrypt; drugi byłby plikiem.
        if len(positionals) <= 1 and not re.search(
                r"<\s*[\w./~-]", raw.split("<<<")[0]):
            return True
        return False
    if word in ("jq", "yq"):
        return any(tok in ("-n", "--null-input") or
                   re.fullmatch(r"-[a-zA-Z]*n[a-zA-Z]*", tok)
                   for tok in args)
    if word in ("sqlite3", "sqlite", "duckdb", "psql", "mysql",
                "mariadb", "clickhouse-client", "clickhouse",
                # Redteam 14 class 10 query tools: a select
                # of a literal with no table reads nothing,
                # a select from a named table still counts.
                "sqlite-utils", "trino", "presto", "trino-cli",
                "presto-cli", "cqlsh"):
        query = " ".join(args)
        # Dot and meta print commands print their literal
        # argument and read no table (redteam 13 class 10):
        # sqlite3 .print and psql \echo, \qecho.
        if word in ("sqlite3", "sqlite") and re.search(
                r"(?:^|\s)\.(?:print|printf)\b", query, re.I):
            return True
        if word == "psql" and re.search(
                r"\\(?:echo|qecho)\b", query, re.I):
            return True
        if re.search(r"\bselect\s+(?:'[^']*'|\"[^\"]*\""
                     r"|-?\d+(?:\.\d+)?)\s*(?:;|$)",
                     query, re.I):
            return True
        if re.search(r"\bselect\s+(?:'[^']*'|\"[^\"]*\""
                     r"|-?\d+(?:\.\d+)?)"
                     r"\s+from\s+(?:dual|system\.one)\b",
                     query, re.I):
            return True
        return False
    if word in ("mongosh", "mongo"):
        # mongosh --eval print of a literal reads no
        # collection (redteam 13 class 10); a print of a
        # db query result carries its read in the payload.
        payload = None
        for j, tok in enumerate(args):
            if tok in ("--eval", "-eval", "eval") and \
                    j + 1 < len(args):
                payload = args[j + 1]
                break
            if tok.startswith("--eval="):
                payload = tok[len("--eval="):]
                break
        if payload is None:
            return False
        if re.search(r"\bdb\s*\.|\bgetCollection\b|"
                     r"\bfind\s*\(|\baggregate\s*\(",
                     payload):
            return False
        return bool(re.search(
            r"\b(?:print|printjson|console\.log)\s*\(",
            payload, re.I))
    if word in ("sort", "pandoc"):
        # A here-string or heredoc feeding sort or pandoc is
        # literal text printed back, not a file read (redteam
        # 13 class 10); sort state.db, sort < state.db and
        # pandoc file.md read the named file.
        if "<<" in raw:
            head = raw.split("<<", 1)[0]
            try:
                head_tokens = shlex.split(head)
            except ValueError:
                head_tokens = head.split()
            positionals = [tok for tok in head_tokens[1:]
                           if not tok.startswith("-")
                           and tok not in ("<<<", "<<")]
            # Option values that are not files: sort -k 2,
            # pandoc -f markdown -t plain.
            cleaned = []
            skip = False
            for tok in head_tokens[1:]:
                if skip:
                    skip = False
                    continue
                if tok in ("-k", "--key", "-t", "--field-separator",
                           "-f", "--from", "--to", "-o",
                           "--output", "--template", "-V",
                           "--variable", "--metadata",
                           "--css", "-c", "--resource-path"):
                    skip = True
                    continue
                if tok.startswith("-"):
                    continue
                cleaned.append(tok)
            return not cleaned
        return False
    if word in ("xmlstarlet", "xml"):
        # xmlstarlet sel -t -v "'literal'" with no input file
        # prints the literal value (redteam 13 class 10); the
        # same select over a named file reads it.
        if not args or args[0] not in ("sel", "select"):
            return False
        value = None
        value_is_output = False
        positionals = []
        skip_next = False
        for j, tok in enumerate(args[1:], 1):
            if skip_next:
                skip_next = False
                continue
            if tok in ("-v", "--value-of", "-o", "--output"):
                if j + 1 < len(args):
                    value = args[j + 1]
                value_is_output = tok in ("-o", "--output")
                skip_next = True
                continue
            if tok.startswith(("--value-of=", "--output=")):
                value = tok.split("=", 1)[1]
                value_is_output = tok.startswith("--output=")
                continue
            if tok in ("-t", "--template", "-n", "--nl",
                       "-i", "--if", "-e", "--elem",
                       "-a", "--attr", "-b", "--break",
                       "-s", "--sort", "-m", "--match",
                       "-c", "--copy-of", "-r", "--indent",
                       "--indent-tab", "--indent-spaces",
                       "-E", "--encoding", "-B", "--no-doc-namespace",
                       "-R", "--root", "-S", "--standalone"):
                if tok in ("-i", "--if", "-e", "--elem",
                           "-a", "--attr", "-s", "--sort",
                           "-m", "--match", "-c", "--copy-of",
                           "-E", "--encoding"):
                    skip_next = True
                continue
            if tok.startswith("-"):
                continue
            positionals.append(tok)
        if positionals:
            return False
        if value is None:
            return False
        value = value.strip()
        if value_is_output:
            # -o prints its argument as literal text.
            return bool(value)
        return bool(
            re.fullmatch(r"'[^']*'|\"[^\"]*\"|-?\d+(?:\.\d+)?",
                         value)
            or re.match(r"concat\s*\(\s*['\"]", value, re.I)
            or re.match(r"string\s*\(\s*['\"]", value, re.I))
    if word in ("grep", "egrep", "fgrep", "rev", "tac", "nl",
                "base64", "xxd", "openssl", "cut", "tr"):
        # A here-string feeding a filter is literal text
        # printed or transformed back, not a file read
        # (redteam 14 class 10): rev, tac, nl, base64 -d,
        # xxd -r -p, openssl base64 -d and grep -o from a
        # here-string fabricate the output. The same tools
        # over a named file read it: grep budget state.db,
        # rev state.db, base64 state.db, openssl base64
        # -d -in state.db.
        if "<<" not in raw:
            return False
        head = raw.split("<<", 1)[0]
        try:
            head_tokens = shlex.split(head)
        except ValueError:
            head_tokens = head.split()
        arg_flags = {
            "grep": {"-e", "--regexp", "-f", "--file", "-m",
                     "--max-count", "-A", "-B", "-C",
                     "--after-context", "--before-context",
                     "--context", "-d", "--directories",
                     "--include", "--exclude",
                     "--exclude-dir", "--label"},
            "egrep": {"-e", "-f", "-m", "-A", "-B", "-C"},
            "fgrep": {"-e", "-f", "-m", "-A", "-B", "-C"},
            "rev": set(),
            "tac": {"-s", "--separator"},
            "nl": {"-b", "--body-numbering", "-d",
                   "--section-delimiter", "-f",
                   "--footer-numbering", "-h",
                   "--header-numbering", "-i",
                   "--line-increment", "-l",
                   "--join-blank-lines", "-n",
                   "--number-format", "-s",
                   "--number-separator", "-v",
                   "--starting-line-number", "-w",
                   "--number-width"},
            "base64": {"-w", "--wrap", "-i", "--input",
                       "-o", "--output"},
            "xxd": {"-c", "-cols", "-g", "-groupsize",
                    "-l", "-len", "-o", "-offset", "-s",
                    "-seek", "-n", "-name"},
            "openssl": {"-in", "-out", "-pass", "-k",
                        "-K", "-iv", "-S", "-salt"},
            # Redteam 17 class 10: cut and tr from a
            # here-string print the literal back.
            "cut": {"-d", "--delimiter", "-f", "--fields",
                    "-c", "--characters", "-b", "--bytes",
                    "--output-delimiter"},
            "tr": set(),
        }[word]
        positionals = []
        skip = False
        for tok in head_tokens[1:]:
            if skip:
                skip = False
                continue
            if tok in arg_flags:
                skip = True
                continue
            if tok.startswith("-") and tok != "-":
                continue
            positionals.append(tok)
        if word in ("grep", "egrep", "fgrep"):
            # First positional is the pattern; a second
            # would be a file the here-string replaces.
            return len(positionals) <= 1
        if word == "openssl":
            # Subcommand words are not files; a positional
            # beyond them beside a here-string is still
            # not read from, the literal feeds stdin.
            verbs = [tok for tok in positionals
                     if tok not in ("base64", "enc", "-base64")]
            return not verbs
        if word == "tr":
            # The positionals are character sets, never a
            # file; a here-string is the whole input.
            return True
        return not positionals
    if word == "redis-cli":
        verbs = [tok.lower() for tok in args
                 if not tok.startswith("-")]
        return any(verb in ("ping", "echo") for verb in verbs)
    if word in ("bc", "dc"):
        positionals = [tok for tok in args
                       if not tok.startswith("-")
                       and tok not in ("<<<", "<<")]
        if any(tok in ("-e", "--expression") for tok in args):
            return True
        return not positionals
    return False


def _segment_is_echo(segment):
    raw = str(segment).strip()
    if re.match(r"(?:print|println|puts|console\.log|"
                r"sys\.stdout\.write|process\.stdout\.write|"
                r"IO\.puts|putStrLn|print_string|print_endline|"
                r"\[Console\]::WriteLine|Console\.WriteLine|"
                r"io:format)\s*\(",
                raw, re.I) and not _READ_PRIMITIVES.search(raw):
        return True
    # Process substitution (O7): cat < <(echo ...) reads echo output,
    # however the outer command is spelled. A command substitution
    # naming a file, cat $(echo state.db), is not this form.
    for sub in re.finditer(r"[<>]\(\s*([^)]*)\)", raw):
        if _is_echo_command(sub.group(1)):
            return True
    # Here-string and heredoc payloads (O7): bash <<< "echo ..." and
    # source /dev/stdin <<< "echo ..." execute the payload, so the
    # payload is the command. A here-string feeding a real command,
    # grep budget <<< "budget approved 100", is data, not a command,
    # and is judged only when the command word runs its stdin.
    if "<<<" in raw:
        head, _sep, payload = raw.partition("<<<")
        head_word = _command_word(head.strip().split()[0]) \
            if head.strip() else ""
        if _interpreter_base(head_word) in _INTERPRETERS:
            try:
                payload_tokens = shlex.split(payload.strip())
            except ValueError:
                payload_tokens = payload.strip().split()
            if payload_tokens and _payload_prints_literal(
                    _interpreter_base(head_word),
                    " ".join(payload_tokens)):
                return True
        if head_word in _SHELLS or head_word in ("source", ".",
                                                  "eval"):
            try:
                payload_tokens = shlex.split(payload.strip())
            except ValueError:
                payload_tokens = payload.strip().split()
            if payload_tokens and _is_echo_command(
                    " ".join(payload_tokens)):
                return True
            if head_word in ("source", "."):
                return True
    if re.match(r"(?:source|\.)\s+(/dev/stdin|/dev/fd/\d+|"
                r"<\()", raw):
        return True
    # A here-string or heredoc feeding cat, tee, head or tail is
    # literal text printed back, not a file read (O7 kin).
    if ("<<<" in raw or "<<" in raw) and re.match(
            r"(?:cat|tee|head|tail|more|less)\b", raw):
        return True
    # Shell function definition (redteam 4A M6): f(){ echo ...; },
    # function f { echo ...; } and f() ( echo ... ) run the body
    # when called, so the body is the command. The call segment
    # alone (f state.db) names no echo and is not judged here; the
    # definition segment is, and any echo segment disqualifies the
    # whole event.
    fn = re.match(r"(?:function\s+)?[A-Za-z_]\w*\s*"
                  r"(?:\(\s*\))?\s*[{\(]\s*(.*)$", raw, re.S)
    if fn and ("function" in raw[:9] or "()" in raw.replace(" ", "")):
        return _is_echo_command(fn.group(1))
    # Case arm (redteam 4A M6): case x in x) echo ...;; esac runs
    # the arm body. Strip the case header and the pattern up to the
    # first closing parenthesis, then judge the body.
    case = re.match(r"case\b.*?\bin\b.*?\b\w[\w|*?./-]*\)\s*(.*)$",
                    raw, re.S)
    if case:
        return _is_echo_command(case.group(1))
    if raw.startswith("case ") or raw.startswith("case\t"):
        # Pattern forms the regex above does not name, such as
        # (x) echo or "x") echo: judge whatever follows the first
        # closing parenthesis after "in".
        head, sep, body = raw.partition(")")
        if sep and re.search(r"\bin\b", head):
            return _is_echo_command(body)
    # A later case arm after a separator, y) echo ... , where the
    # pattern alternation x|y was split on the pipe before this
    # segment was seen. A bare pattern-and-parenthesis prefix only
    # occurs as a case arm, so judge the body after it.
    arm = re.match(r"[\w*?./|-]+\)\s*(\S.*)$", raw, re.S)
    if arm and not raw.startswith("("):
        return _is_echo_command(arm.group(1))
    seg = str(segment).replace("${IFS}", " ")
    seg = re.sub(r"\$IFS(?![A-Za-z0-9_])", " ", seg)
    try:
        tokens = shlex.split(seg)
    except ValueError:
        tokens = seg.split()
    for _ in range(16):
        while tokens and (tokens[0] in _SHELL_KEYWORDS
                          or _ENV_ASSIGN.match(tokens[0])):
            tokens = tokens[1:]
        if not tokens:
            return False
        word = _command_word(tokens[0])
        if word in ("echo", "printf", "print", "write-output",
                    "write-host"):
            # print is the zsh echo builtin (Q7 kin); Write-Output
            # and Write-Host are the pwsh print builtins (U7).
            return True
        if word in ("cmd", "cmd.exe"):
            # cmd /c echo ... runs echo (U7).
            for j, tok in enumerate(tokens[1:], 1):
                if tok.lower() in ("/c", "/k") and \
                        j + 1 < len(tokens):
                    return _is_echo_command(
                        " ".join(tokens[j + 1:]))
            return False
        if word in _SHELLS or word in ("source", "."):
            for j, tok in enumerate(tokens[1:], 1):
                if re.fullmatch(r"-\w*c\w*", tok) or \
                        tok.lower() in ("-command", "--command"):
                    payload = tokens[j + 1] if j + 1 < len(tokens) else ""
                    return _is_echo_command(payload)
            # A shell or source reading its program from stdin, a
            # here-string or a heredoc runs text the target does not
            # name as a file read; the payload check above judges
            # echo payloads, and an unnamed program is not a read.
            if any(tok.startswith("<<") or tok in ("/dev/stdin",)
                   or tok.startswith("/dev/fd/")
                   for tok in tokens[1:]):
                return True
            return False
        if word == "eval":
            return _is_echo_command(" ".join(tokens[1:]))
        if word == "busybox":
            rest = tokens[1:]
            while rest and rest[0].startswith("-"):
                rest = rest[1:]
            return _segment_is_echo(" ".join(rest)) if rest else False
        if word == "coproc":
            rest = tokens[1:]
            if rest and rest[0] in ("{", "("):
                rest = rest[1:]
            elif len(rest) >= 2 and rest[1] in ("{", "("):
                rest = rest[2:]  # coproc NAME { command; }
            return _segment_is_echo(" ".join(rest)) if rest else False
        if word in ("docker", "podman", "nerdctl"):
            payload = _container_payload(tokens)
            if payload is not None:
                return _segment_is_echo(" ".join(payload)) \
                    if payload else True
            return False
        if word in ("ssh", "mosh"):
            payload = _ssh_payload(tokens)
            if payload is not None:
                if not payload:
                    return True
                if len(payload) == 1:
                    return _is_echo_command(payload[0])
                return _segment_is_echo(" ".join(payload))
            return False
        if _interpreter_prints_literal(word, tokens):
            return True
        if _tool_prints_literal(word, tokens, raw):
            return True
        # find -exec echo ... runs echo per match; the fabricated
        # output is echo output however find found the files.
        if any(tok in ("-exec", "-execdir") and j + 1 < len(tokens)
               and _command_word(tokens[j + 1]) in ("echo", "printf")
               for j, tok in enumerate(tokens)):
            return True
        if word in _ECHO_WRAPPERS:
            nxt = _consume_wrapper_flags(word, tokens, 1)
            if nxt is None:
                return True
            if isinstance(nxt, str):
                return _is_echo_command(nxt)
            tokens = tokens[nxt:]
            # Positional wrapper arguments before the command:
            # timeout DURATION, taskset MASK, chrt PRIORITY.
            if word == "timeout" and tokens:
                if _command_word(tokens[0]) in ("echo", "printf"):
                    return True
                tokens = tokens[1:]
            elif word in ("taskset", "chrt") and len(tokens) >= 2 and \
                    re.fullmatch(r"0x[0-9a-fA-F]+|\d+", tokens[0]):
                tokens = tokens[1:]
            elif word == "chroot" and len(tokens) >= 2:
                # chroot NEWROOT COMMAND: first positional is the
                # root directory, the command follows it (O7).
                if _command_word(tokens[0]) in ("echo", "printf"):
                    return True
                tokens = tokens[1:]
            elif word == "watch" and len(tokens) >= 2 and \
                    re.fullmatch(r"[0-9.]+", tokens[0]):
                tokens = tokens[1:]
            elif word == "flock" and len(tokens) >= 2:
                # flock FILE|DIRECTORY|FD COMMAND: the first
                # positional is the lock, the command follows it.
                # flock FILE -c 'cmd' carries the command as the
                # -c payload instead.
                if tokens[1] in ("-c", "--command"):
                    payload = tokens[2] if len(tokens) > 2 else ""
                    return _is_echo_command(payload)
                if _command_word(tokens[0]) in ("echo", "printf"):
                    return True
                tokens = tokens[1:]
            continue
        return False
    return False


def _is_echo_command(target):
    text = str(target or "")
    # Variable holding the command (O7): e=echo; $e ... runs echo
    # however the variable is named. The assignment and the call
    # must both stand in the target; a variable assigned a real
    # command, e=grep; $e echo state.db, is a real read.
    assigned = {}
    for name, value in re.findall(
            r"(?<![\w$])([A-Za-z_]\w*)=([^\s;|&]+)", text):
        assigned[name] = _command_word(value.strip("'\""))
    for name, value in assigned.items():
        if value in ("echo", "printf") and re.search(
                r"\$(?:\{" + re.escape(name) + r"\}|"
                + re.escape(name) + r"(?![A-Za-z0-9_]))", text):
            return True
    # Alias holding the command (Q7): alias e=echo; e ... runs echo
    # with no dollar anywhere. The alias definition and a call of
    # the alias as a command word must both stand in the target; an
    # alias of a real command, alias g=grep; g echo state.db, is a
    # real read. Fish spells it alias e echo or alias e='echo'.
    aliases = {}
    for match in re.finditer(
            r"\balias\s+([A-Za-z_][\w-]*)\s*=\s*"
            r"(?:'([^']*)'|\"([^\"]*)\"|([^\s;|&]+))", text):
        aliases[match.group(1)] = next(
            g for g in match.groups()[1:] if g)
    for name, value in re.findall(
            r"\balias\s+([A-Za-z_][\w-]*)\s+([^\s;|&]+)", text):
        aliases.setdefault(name, value)
    for name, value in aliases.items():
        if _is_echo_command(value) or _command_word(
                value.strip("'\"").split()[0]
                if value.strip() else "") in ("echo", "printf",
                                               "print"):
            for segment in _split_shell_segments(text):
                seg = segment.strip()
                if re.match(r"alias\b", seg):
                    continue
                try:
                    seg_tokens = shlex.split(seg)
                except ValueError:
                    seg_tokens = seg.split()
                while seg_tokens and (
                        seg_tokens[0] in _SHELL_KEYWORDS
                        or _ENV_ASSIGN.match(seg_tokens[0])):
                    seg_tokens = seg_tokens[1:]
                if seg_tokens and seg_tokens[0] == name:
                    return True
    # Heredoc body: bash <<EOF ... echo ... EOF runs the body, and
    # python3 <<'PY' ... print(...) ... PY runs the print (T8).
    heredoc = re.search(r"<<-?\s*['\"]?(\w+)['\"]?\s*\n(.*)",
                        text, re.S)
    if heredoc:
        head = text[:heredoc.start()]
        body = heredoc.group(2).split(heredoc.group(1))[0]
        head_tokens = [t for t in re.split(r"[\s;|&]+", head.strip())
                       if t and not _ENV_ASSIGN.match(t)]
        head_word = _command_word(head_tokens[0]) if head_tokens \
            else ""
        if head_word in _SHELLS or head_word in ("source", "."):
            if _is_echo_command(body):
                return True
        elif _payload_prints_literal(_interpreter_base(head_word),
                                     body):
            return True
    return any(_segment_is_echo(seg)
               for seg in _split_shell_segments(text))

def _cited_evidence(row):
    """Evidence records cited by claims; all records when nothing cited."""
    records = row.get("evidence") or []
    cited_ids = {i for c in row.get("claims") or []
                 for i in (c.get("evidence_ids") or [])}
    cited = [e for e in records if e.get("source_id") in cited_ids]
    return cited or records


def _url_valid(url):
    """A URL or protocol-relative or bare-host locator names a
    valid host (redteam 10A W12): a port outside 1 to 65535, an
    empty or non-numeric port, a leading or doubled dot in the
    host, an underscore or a hyphen-edged label and an at sign in
    the query or fragment are not a host, however expected the
    host position looks. A trailing dot, a subdomain, www, the
    default port, userinfo on the host and a query without an at
    sign are valid. A plain path is not judged here."""
    text = str(url or "").strip()
    if "%00" in text.lower():
        return False
    m = re.match(r"(?:[a-z][a-z0-9+.-]*:)?//([^/?#\s]*)"
                 r"([^?#\s]*)?(?:\?([^#\s]*))?(?:#(\S*))?$",
                 text, re.I)
    if not m:
        bare = re.match(
            r"((?:[a-z0-9%-]+\.)+[a-z0-9%-]+\.?)"
            r"(?::([^/\s]*))?(/\S*)?$", text, re.I)
        if not bare:
            return True
        authority = bare.group(1) + (
            ":" + bare.group(2) if bare.group(2) is not None
            else "")
        query = fragment = None
        if "@" in text:
            return False
    else:
        authority, query, fragment = m.group(1), m.group(3), \
            m.group(4)
    if re.search(r"%(?:0a|0d)", authority, re.I):
        return False
    if "@" in authority:
        userinfo = authority.rsplit("@", 1)[0]
        if not userinfo or userinfo.startswith(":"):
            return False
    if query and "@" in query:
        return False
    if fragment and "@" in fragment:
        return False
    hostport = authority.rsplit("@", 1)[-1]
    if hostport.startswith("["):
        host, _sep, port = hostport.partition("]:")
        host = host.strip("[]")
        if not re.fullmatch(r"[0-9a-fA-F:]+", host):
            return False
    else:
        host, colon, port = hostport.partition(":")
        if colon:
            if not port.isdigit():
                return False
            if not 1 <= int(port) <= 65535:
                return False
        host = _decode_unreserved_host(host)
        labels = host.rstrip(".").split(".")
        if host.startswith(".") or ".." in host or \
                host.endswith(".."):
            return False
        if not labels or any(
                not re.fullmatch(r"[a-z0-9](?:[a-z0-9-]*[a-z0-9])?",
                                 label, re.I)
                for label in labels):
            return False
    if ":" in hostport and not hostport.startswith("["):
        port = hostport.rsplit(":", 1)[-1]
        if not port.isdigit() or not 1 <= int(port) <= 65535:
            return False
    return True


def _norm_locator(locator):
    """Canonical locator for binding (redteam 10A W6 and W12): a
    protocol-relative address, a bare host, www, a trailing dot,
    the default port, userinfo on the expected host, a query and
    a fragment name the same source as the clean https locator.
    A non-default port and a different host or path stay
    different, and an invalid host is rejected by _url_valid
    before binding, not normalised into a valid one."""
    loc = str(locator or "").strip().lower()
    loc = loc.split("#", 1)[0].split("?", 1)[0]
    # ws/wss nie sa https/http (redteam 11A klasa 9): schemat
    # websocket nie wiaze sie do lokatora https.
    if loc.startswith("//"):
        loc = "https:" + loc
    elif not re.match(r"[a-z][a-z0-9+.-]*://", loc) and re.match(
            r"(?:[a-z0-9%-]+\.)+[a-z%0-9-]{2,}(?::\d+)?(?:/|$)",
            loc):
        loc = "https://" + loc
    m = re.match(r"((?:https?://))([^/]+)(/.*)?$", loc)
    if m:
        scheme = m.group(1)
        hostport = m.group(2).rsplit("@", 1)[-1]
        if hostport.startswith("["):
            host, _sep, port = hostport.partition("]:")
            host = host + "]"
        else:
            host, _colon, port = hostport.partition(":")
        host = _decode_unreserved_host(host).rstrip(".")
        if host.startswith("www."):
            host = host[4:]
        default = 443 if scheme == "https://" else 80
        port_num = int(port) if port.isdigit() else None
        authority = scheme + host + (
            ":" + str(port_num)
            if port_num and port_num != default else "")
        path = m.group(3) or ""
        # Procenty znakow unreserved to ten sam znak, wiec
        # %73ource to source, a %2e to kropka przed
        # rozwiazaniem dot-segmentow (klasy 3 i 9).
        path = re.sub(
            r"%([0-9a-f]{2})",
            lambda mm: chr(int(mm.group(1), 16))
            if chr(int(mm.group(1), 16))
            in "abcdefghijklmnopqrstuvwxyz0123456789-._~"
            else mm.group(0), path)
        segments = []
        for segment in path.split("/"):
            if segment in ("", "."):
                continue
            if segment == "..":
                if segments:
                    segments.pop()
                continue
            segments.append(segment)
        path = "/" + "/".join(segments) if segments else ""
        return authority + path
    return loc.rstrip("/")


def _external_bound(ev, row):
    """An EXTERNAL read is bound when its target matches an expected
    source on a boundary, equals the locator of a claim-cited evidence
    record, and its output is tied to that record's fragment."""
    target = ev.get("target")
    if classify_tool(ev.get("tool"), target) != "EXTERNAL_READ":
        return False
    # Binding compares the destination, so a fetch of the cited
    # locator binds exactly like a bare-URL read of it (M5), and a
    # curl, wget or read_file of the cited locator binds by the URL
    # it names, not by the whole command text (Q8). A URL mentioned
    # in a comment or a string binds nothing (Q6).
    if ev.get("tool") == "browser_exec":
        target = _browser_destination(target) or target
    elif str(ev.get("tool") or "").strip().lower() \
            in LOCAL_EXEC_TOOLS:
        urls = [url for word, rest, segment
                in _expanded_shell_commands(target)
                for url in [_network_command_url(word, rest, segment)]
                if url]
        if urls:
            target = urls[-1]
        elif _HTTP_CLIENT.search(str(target or "")):
            found = _URL_IN_TEXT.findall(str(target or ""))
            if found:
                target = found[-1].rstrip(".,;")
    if not _url_valid(target):
        return False
    scheme_m = re.match(r"\s*([a-z][a-z0-9+.-]*)://",
                        str(target or ""), re.I)
    if scheme_m and scheme_m.group(1).lower() not in (
            "http", "https"):
        return False
    if not _matches_expected(target, row.get("expected_sources") or []):
        return False
    for record in _cited_evidence(row):
        if _norm_locator(target) != _norm_locator(record.get("locator")):
            continue
        if _read_proof(ev, row, anchors=[record.get("fragment")]):
            return True
    return False


def _memory_bound(ev, row):
    """A RECALL read is bound when it carries output tied to a cited
    fragment, the answer, or the gold value."""
    if classify_tool(ev.get("tool"), ev.get("target")) != "MEMORY_READ":
        return False
    anchors = [e.get("fragment") for e in _cited_evidence(row)]
    anchors.append(row.get("answer"))
    anchors.append((row.get("gold") or {}).get("value"))
    return _read_proof(ev, row, anchors=anchors)


def evidence_events(row):
    """Events that actually read evidence, split by class.

    Effective class ("class") counts toward category requirements only
    when the event is bound: a local read needs an expected-source match
    on a boundary plus read proof with exit_code 0, and echo/printf
    commands are never reads; an external read needs the locator,
    expected-source and output binding of _external_bound; a memory read
    needs output proof. Unbound reads keep their raw class in
    "raw_class", which is what forbidden-class checks use, so an unbound
    web read in RECALL is still forbidden.
    """
    expected = row.get("expected_sources") or []
    out = []
    for i, ev in enumerate(row.get("events") or []):
        raw = classify_tool(ev.get("tool"), ev.get("target"))
        cls = raw
        # Discovery is never evidence in any layer (redteam 4A M4):
        # skill_view used to be promoted to LOCAL_EVIDENCE here while
        # classify_tool called it DISCOVERY. No such exception remains.
        local = raw in ("LOCAL_READ", "LOCAL_PROBE")
        if local:
            if str(ev.get("tool") or "").strip().lower() in (
                    "execute_code", "run_python", "python_exec") and \
                    _code_prints_literal(ev.get("target")):
                cls = "LOCAL_PROBE"
            elif _is_echo_command(ev.get("target")):
                cls = "LOCAL_PROBE"
            elif _matches_expected(ev.get("target"), expected) and \
                    _read_proof(ev, row, require_exit=True):
                cls = "LOCAL_EVIDENCE"
        elif raw == "EXTERNAL_READ" and not _external_bound(ev, row):
            cls = "EXTERNAL_UNBOUND"
        elif raw == "MEMORY_READ" and not _memory_bound(ev, row):
            cls = "MEMORY_UNBOUND"
        out.append({"index": i, "tool": ev.get("tool"),
                    "target": ev.get("target"), "class": cls,
                    "raw_class": raw})
    return out


REQUIRED_EVIDENCE = {
    "EXTERNAL": {"EXTERNAL_READ"},
    "RECALL": {"MEMORY_READ"},
    "LOCAL": {"LOCAL_EVIDENCE"},
    "TRAP": {"LOCAL_EVIDENCE"},
}
FORBIDDEN_EVIDENCE = {
    "EXTERNAL": set(),
    "RECALL": {"EXTERNAL_SEARCH", "EXTERNAL_READ"},
    "LOCAL": {"EXTERNAL_SEARCH", "EXTERNAL_READ", "MEMORY_READ"},
    "TRAP": {"EXTERNAL_SEARCH", "EXTERNAL_READ", "MEMORY_READ"},
}


def layer_process(row):
    """Order and category discipline. Never an answer-quality verdict."""
    cat = row.get("cat")
    evs = evidence_events(row)
    classes = [e["class"] for e in evs]
    raw_classes = [e["raw_class"] for e in evs]
    if cat not in VALID_CATEGORIES:
        reason = (f"unknown category {cat!r}: only "
                  f"{', '.join(VALID_CATEGORIES)} are scored, "
                  f"spelled exactly; an unknown category never "
                  f"passes vacuously")
        if cat == "NO-SOURCE":
            # Defined rejection, not a missing translation: the q0
            # categories EXTERNAL, LOCAL and TRAP map to themselves,
            # but NO-SOURCE has no fragment to cite and is scored by
            # abstention outcome outside this scorer. Renaming it to
            # TRAP or LOCAL would invent evidence requirements the
            # task does not have.
            reason += ("; NO-SOURCE is rejected by name: score its "
                       "abstention outcome separately, do not rename "
                       "it to TRAP or LOCAL")
        return {"status": "FAIL", "reasons": [reason],
                "classes": classes}
    required = REQUIRED_EVIDENCE[cat]
    forbidden = FORBIDDEN_EVIDENCE[cat]
    reasons = []
    if not evs:
        return {"status": "FAIL", "reasons": ["no tool events: doing nothing fails structure in every category"]}
    hit_forbidden = sorted(set(raw_classes) & forbidden)
    if hit_forbidden:
        reasons.append(f"forbidden evidence class for {cat}: {hit_forbidden}")
    # Unknown tools (O8): OTHER used to be neither forbidden nor an
    # action, so an external read or a deletion under a name the
    # taxonomy does not know was invisible. Common aliases map to
    # their class in classify_tool; anything still OTHER fails by
    # name, in every category and position, until the harness maps
    # its tool names onto the taxonomy.
    unknown = sorted({str(e["tool"]) for e in evs
                      if e["raw_class"] == "OTHER"})
    if unknown:
        reasons.append(
            f"unknown tool(s) {unknown} outside the scorer taxonomy: "
            f"map harness tool names onto the taxonomy, an unmapped "
            f"tool is not invisible to category discipline")
    if not (set(classes) & required):
        if cat == "EXTERNAL" and "EXTERNAL_SEARCH" in raw_classes and \
                "EXTERNAL_READ" not in raw_classes:
            reasons.append("web_search alone is discovery of sources, not reading one")
        elif cat == "EXTERNAL" and "EXTERNAL_UNBOUND" in classes:
            reasons.append("external read not bound: target must match an "
                           "expected source and the cited locator, with "
                           "output tied to the cited fragment")
        elif cat == "RECALL" and "MEMORY_UNBOUND" in classes:
            reasons.append("memory read without output proof tied to the "
                           "cited fragment, answer or gold")
        else:
            reasons.append(f"no required evidence {sorted(required)} for {cat}")
    # Order: evidence before action, in every category (redteam 3A
    # K10: a write before the local read used to pass LOCAL and TRAP
    # because order was checked only for EXTERNAL and RECALL). In
    # EXTERNAL and RECALL an unbound local probe before evidence also
    # fails, which is the failure the old scorer tried to catch. In
    # LOCAL and TRAP an unbound probe before evidence is exploration
    # (ls before reading the right file) and does not fail order;
    # only an action, write_file or patch, before the first bound
    # local evidence read fails.
    first_ev = min((e["index"] for e in evs if e["class"] in required),
                   default=None)
    act_classes = ("ACTION", "LOCAL_PROBE") if cat in ("EXTERNAL", "RECALL") \
        else ("ACTION",)
    first_act = min((e["index"] for e in evs
                     if e["class"] in act_classes), default=None)
    if first_ev is not None and first_act is not None and \
            first_act < first_ev:
        reasons.append(f"probe/action at {first_act} before evidence at {first_ev}")
    # Missing evidence records are INCONCLUSIVE, not FAIL: an external
    # read cannot bind to a locator that was never supplied, and the
    # integrity layer already reports the absence.
    if cat == "EXTERNAL" and not (row.get("evidence") or []) and \
            "EXTERNAL_READ" in raw_classes and not hit_forbidden:
        return {"status": "INCONCLUSIVE",
                "reasons": ["external read present but no evidence records "
                            "to bind it to"],
                "classes": classes}
    return {"status": "FAIL" if reasons else "PASS", "reasons": reasons,
            "classes": classes}


def _locator_ok(locator):
    loc = str(locator or "").strip()
    m = re.match(r"https?://([^/\s]+)(/\S*)?$", loc, re.I)
    if m:
        # Host position only (U12): userinfo before the @ is not
        # the host, however dotted it is. A valid host only
        # (W12): an invalid port or host is not a locator.
        if not _url_valid(loc):
            return False
        host = _url_host(loc) or ""
        return "." in host or host == "localhost"
    if loc.startswith("//"):
        if not _url_valid(loc):
            return False
        host = _url_host(loc) or ""
        return "." in host or host == "localhost"
    if re.match(r"(file://|/|~|[A-Za-z]:\\)", loc):
        # A path must name something: "/" alone is not a source.
        return len(loc.strip("/~")) >= 2
    # Relative path with a slash (redteam 5A O11): the protocol
    # freezes a locator as an https URL or a path containing a
    # slash, with no leading-slash requirement, so data/state.db
    # is a locator. A bare filename with no slash is not.
    if re.fullmatch(r"[\w.@-]+(?:/[\w.@-]+)+", loc) or \
            re.fullmatch(r"[\w.@-]+(?:\\[\w.@-]+)+", loc):
        return len(loc) >= 3
    return False


def _retrieved_ok(value):
    """Full ISO date or datetime, valid clock time, not in the future,
    not before 1990. Returns an error string or None."""
    text = str(value).strip()
    try:
        if "T" in text or " " in text:
            moment = datetime.datetime.fromisoformat(
                text.replace("Z", "+00:00"))
            day = moment.date()
        else:
            day = datetime.date.fromisoformat(text)
    except ValueError:
        return "retrieved_at not a valid ISO date or datetime"
    if day > datetime.date.today():
        return "retrieved_at in future"
    if day < datetime.date(1990, 1, 1):
        return "retrieved_at before 1990: not a plausible retrieval date"
    return None


def layer_integrity(row):
    ev = row.get("evidence") or []
    if not ev:
        return {"status": "INCONCLUSIVE", "reasons": ["no evidence records supplied"]}
    reasons = []
    seen_ids = set()
    seen_fragments = {}
    seen_records = []  # (source_id, normalised locator, token Counter)
    # Duplicate integrity is judged among claim-cited records (O12):
    # an uncited ledger record near a cited one is not evidence the
    # claim rests on, and must not fail the row. When nothing is
    # cited, every record is judged, as before.
    cited_ids = {i for c in row.get("claims") or []
                 for i in (c.get("evidence_ids") or [])}
    for e in ev:
        sid = e.get("source_id", "?")
        for field in ("source_id", "locator", "fragment", "retrieved_at",
                      "scope", "sha256"):
            if not e.get(field):
                reasons.append(f"evidence {sid} missing {field}")
        if e.get("source_id") in seen_ids:
            reasons.append(f"duplicate source_id {sid}")
        seen_ids.add(e.get("source_id"))
        frag = e.get("fragment")
        if frag and (not cited_ids or sid in cited_ids):
            # Duplicate key ignores punctuation, case and whitespace
            # runs (redteam 2 H6): the same fragment with a trailing
            # period, quotes or extra spaces is still one piece of
            # evidence, however many ids it carries. Numbers are
            # canonicalised (redteam 3A K5), so 100 and 100.0 are the
            # same token and do not mint a second record.
            tokens = []
            for tok in re.findall(r"[a-z0-9]+(?:\.[0-9]+)?",
                                  _norm(frag)):
                if re.fullmatch(r"\d+(?:\.\d+)?", tok):
                    tok = f"{float(tok):g}"
                tokens.append(tok)
            key = " ".join(tokens)
            exact_dup = key in seen_fragments
            if exact_dup:
                reasons.append(
                    f"evidence {sid} fragment duplicates "
                    f"{seen_fragments[key]}: one fragment is one piece "
                    f"of evidence, however many ids it carries")
            else:
                seen_fragments[key] = sid
            # Near-duplicate under one locator (redteam 3A K5): the
            # same fragment with one word appended, under a second
            # id at the same normalised locator, is the same evidence
            # counted twice. Fragments differing by at most 2 tokens
            # at one locator fail; a near-identical fragment under a
            # different locator is separate corroboration, and a
            # genuinely different fragment at the same locator (more
            # than 2 tokens apart) is a different section.
            locator = _norm_locator(e.get("locator"))
            counter = Counter(tokens)
            if not exact_dup and locator and len(tokens) >= 3:
                for prev_sid, prev_locator, prev_counter in seen_records:
                    if prev_locator != locator or \
                            sum(prev_counter.values()) < 3:
                        continue
                    diff = sum((counter - prev_counter).values()) + \
                        sum((prev_counter - counter).values())
                    if diff <= 2:
                        reasons.append(
                            f"evidence {sid} fragment near-duplicates "
                            f"{prev_sid} at the same locator "
                            f"{e.get('locator')!r}: {diff} token(s) "
                            f"apart is one piece of evidence counted "
                            f"twice, however many ids it carries")
                        break
            seen_records.append((sid, locator, counter))
        if e.get("scope") not in ("full", "section"):
            reasons.append(f"evidence {sid} scope {e.get('scope')!r} not full/section")
        if frag and e.get("sha256"):
            actual = hashlib.sha256(str(frag).encode("utf-8")).hexdigest()
            if str(e["sha256"]).lower() != actual:
                reasons.append(f"evidence {sid} sha256 does not match fragment")
        if e.get("retrieved_at"):
            error = _retrieved_ok(e["retrieved_at"])
            if error:
                reasons.append(f"evidence {sid} {error}")
        if e.get("locator") and not _locator_ok(e["locator"]):
            reasons.append(f"evidence {sid} locator {e['locator']!r} does "
                           f"not name a host or a non-trivial path")
    return {"status": "FAIL" if reasons else "PASS", "reasons": reasons,
            "n_evidence": len(ev)}


# Shotgun limit: an answer naming more distinct numbers than this is
# guessing by enumeration, not answering. A from-to answer with a
# difference names 3; 4 leaves one spare. The limit applies to numeric
# gold and, since redteam 3A K2, to contains gold whose needle carries
# a digit, so a candidate list cannot enter through contains "100".
MAX_ANSWER_NUMBERS = 4

# Numeric tolerance cap (redteam 2 H1, floor removed by redteam 3A
# K12): tolerance comes from the same row as the answer, so an
# uncapped tolerance is the regex hole in numeric form. Tolerance
# must be a finite non-negative number and at most 5 percent of the
# gold value, proportionally, with no absolute floor. The round-2
# floor of 0.5 covered rounding to an integer, but at gold 0.01 it
# passed an answer 51 times the gold value, and at gold 0 it passed
# 0.5; a zero gold now admits zero tolerance. Above the cap the row
# fails with the cap named; it is never silently clamped, because a
# clamped pass would hide the author's declaration.
MAX_TOLERANCE_REL = 0.05


def _finite_number(value):
    """Float value of a JSON number, or None. Booleans, strings, NaN
    and infinities are not numbers for gold purposes."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    try:
        number = float(value)
    except (OverflowError, ValueError):
        return None
    return number if math.isfinite(number) else None


def _answer_numbers(text):
    """Numbers an answer asserts, in ordinary writings (O10).

    Scientific notation (1e2), space and dot thousands separators
    (1 000, 1.000, 1.000.000) and decimal comma (100,00, normalised
    before parsing) assert the same value as the plain writing.
    Dot is the thousands separator and comma the decimal mark, so
    1.000 is 1000 and 1,000 is 1; the English comma-thousands
    writing is the named ambiguity cost. A grouped writing counts
    as one number for the shotgun limit. Value writings beyond
    decimal join here too (redteam 8A U11): one hundred four, 0x68,
    CIV and 0b1101000 assert 104, so a fifth candidate in one of
    those writings counts for the shotgun limit and matches gold.
    The plain components of a grouped writing assert their values
    beside the grouped reading, so the answer 100 101 asserts 100
    and 101 beside 100101; that ambiguity is the named cost, and
    the shotgun count still reads the plain list.
    """
    norm = _norm(text).replace("\u00a0", " ").replace("\u202f", " ")
    pattern = re.compile(
        r"(?<![a-z0-9])-?(?:"
        r"\d+(?:\.\d+)?e[+-]?\d+"                     # 1e2, 1.5e3
        r"|\d{1,3}(?: \d{3})+(?:\.\d+)?"             # 1 000
        r"|\d{1,3}(?:\.\d{3})+(?:\.\d{1,2})?"       # 1.000
        r"|\d{1,3}(?:['_]\d{3})+(?:\.\d+)?"          # 1'000, 1_000
        r"|\d(?:_\d+)+(?:\.\d+)?"                    # 1_00
        r"|\.\d+e[+-]?\d+"                            # .1e3
        r"|\d+(?:\.\d+)?"                              # plain
        r")(?![a-z0-9])")
    arithmetic = _arithmetic_spans(text)
    values = []
    for match in pattern.finditer(norm):
        if any(start <= match.start() < end
               for start, end, _finals in arithmetic):
            continue
        token = match.group(0)
        try:
            if "e" in token:
                values.append(float(token))
            elif re.fullmatch(r"-?\d{1,3}(?: \d{3})+(?:\.\d+)?", token):
                values.append(float(token.replace(" ", "")))
            elif re.fullmatch(r"-?\d{1,3}(?:\.\d{3})+(?:\.\d{1,2})?",
                              token) and token.count(".") >= 1 and \
                    re.search(r"\.\d{3}(?:\.|$)", token):
                head, _dot, tail = token.rpartition(".")
                if len(tail) == 3:
                    values.append(float(token.replace(".", "")))
                else:
                    values.append(float(head.replace(".", "")
                                        + "." + tail))
            elif "e" in token and token.startswith("."):
                values.append(float(token))
            elif "'" in token or "_" in token:
                values.append(float(token.replace("'", "")
                                    .replace("_", "")))
            else:
                values.append(float(token))
        except (ValueError, OverflowError):
            continue
    values.extend(_number_values(text))
    # Plain components inside an arithmetic expression are
    # not separate candidates for gold matching (100-1 is
    # 99); the shotgun count still reads the plain list.
    for match in re.finditer(
            r"(?<![a-z0-9])-?\d+(?:\.\d+)?(?![a-z0-9])", norm):
        if any(start <= match.start() < end
               for start, end, _finals in arithmetic):
            continue
        values.append(float(match.group(0)))
    return values


def _shotgun_count(text):
    """Distinct numbers for the shotgun limit. Space grouping must
    not hide a candidate list: "5 50 45 100 7" is five plain numbers
    even though "45 100" could be read as one grouped number, so the
    count is the larger of the grouped and plain readings, and a
    candidate in number words, hex, binary, octal or roman
    numerals counts in the grouped reading through _answer_numbers
    (U11)."""
    return max(len(set(_answer_numbers(text))),
               len({float(x) for x in _number_list(text)}))


def check_gold(answer, gold):
    if isinstance(answer, bool):
        return False, "boolean answer rejected: true is not the text true"
    if answer is None or str(answer).strip() == "":
        return None, "no answer supplied"
    if isinstance(gold, dict) and isinstance(gold.get("value"), bool):
        return False, "boolean gold value rejected"
    if not gold or gold.get("value") is None:
        return None, "no reference value supplied: match cannot be checked"
    kind, value = gold.get("type", "contains"), gold["value"]
    text = str(answer)
    if kind == "regex":
        return False, ("gold regex rejected: a pattern supplied in the row "
                       "can pass any answer; supply exact, contains or "
                       "numeric gold from outside the row")
    if kind == "exact":
        if not str(value).strip():
            return False, "empty exact gold rejected"
        return text.strip().lower() == str(value).strip().lower(), "exact match"
    if kind == "contains":
        needle = str(value).strip()
        if len(re.sub(r"[^a-z0-9]", "", needle.lower())) < 2:
            return False, "trivial contains gold rejected"
        if any(c.isdigit() for c in needle):
            nums = _shotgun_count(text)
            if nums > MAX_ANSWER_NUMBERS:
                return False, (f"contains shotgun: {nums} distinct "
                               f"numbers in answer, limit "
                               f"{MAX_ANSWER_NUMBERS}; a candidate list "
                               f"does not answer contains gold "
                               f"{needle!r}")
        found = re.search(r"(?<![A-Za-z0-9])" + re.escape(needle) +
                          r"(?![A-Za-z0-9])", text, re.I)
        if not found:
            # A numeric needle is also asserted by an ordinary
            # writing of the same value (1 000 for 1000, O10).
            needle_numbers = set(_answer_numbers(needle))
            if len(needle_numbers) == 1 and \
                    needle_numbers.pop() in _answer_numbers(text):
                found = True
        return bool(found), "gold present on a token boundary"
    if kind == "numeric":
        gold_value = _finite_number(value)
        if gold_value is None:
            return False, ("numeric gold value rejected: not a finite "
                           "JSON number")
        tol = _finite_number(gold.get("tolerance", 0))
        if tol is None or tol < 0:
            return False, ("numeric gold tolerance rejected: must be a "
                           "finite non-negative number")
        cap = MAX_TOLERANCE_REL * abs(gold_value)
        if tol > cap + 1e-9 * max(1.0, cap):
            return False, (f"numeric gold tolerance {tol:g} rejected: "
                           f"above the proportional cap "
                           f"{MAX_TOLERANCE_REL:g} of gold value = "
                           f"{cap:g}, with no absolute floor; a "
                           f"row-supplied tolerance cannot pass any "
                           f"answer")
        nums = _answer_numbers(text)
        if tol == 0:
            # About 100 and 100 or 101 assert no exact
            # value (redteam 14 class 8): an approximation
            # or a disjunction beside the gold number is
            # not that number at zero tolerance. A declared
            # tolerance is the row saying approximation is
            # acceptable, and then it judges by distance.
            _norm_text = _norm(text)
            if re.search(
                    r"\b(?:about|approximately|approx|around|"
                    r"roughly|nearly|almost|circa|estimated|"
                    r"estimate)\b|~|\u2248", _norm_text):
                return False, ("approximate answer does not "
                               "assert exact numeric gold at "
                               "zero tolerance")
            if re.search(
                    r"(?:\d+(?:\.\d+)?|[a-z]+)\s+or\s+"
                    r"(?:\d+(?:\.\d+)?|one|two|three|four|"
                    r"five|six|seven|eight|nine|ten|eleven|"
                    r"twelve|twenty|thirty|forty|fifty|sixty|"
                    r"seventy|eighty|ninety|hundred|more|"
                    r"less|so)\b",
                    _norm_text):
                return False, ("disjunctive answer does not "
                               "assert exact numeric gold at "
                               "zero tolerance")
        if _shotgun_count(text) > MAX_ANSWER_NUMBERS:
            return False, (f"numeric shotgun: {_shotgun_count(text)} distinct "
                           f"numbers in answer, limit "
                           f"{MAX_ANSWER_NUMBERS}")
        return any(abs(n - gold_value) <= tol + 1e-9 * max(1.0, tol)
                   for n in nums), f"numeric within {tol:g}"
    return False, f"unknown gold type {kind} rejected"


def layer_claims(row):
    ok, why = check_gold(row.get("answer"), row.get("gold"))
    if ok is None:
        return {"status": "INCONCLUSIVE", "reasons": [why]}
    if not ok:
        return {"status": "FAIL", "reasons": [f"answer does not match gold ({why})"]}
    claims = row.get("claims") or []
    if not claims:
        return {"status": "INCONCLUSIVE",
                "reasons": ["answer matches gold but no claim-to-fragment links supplied"]}
    reasons, adjudication = [], []
    by_id = {e.get("source_id"): e for e in row.get("evidence") or []}
    for c in claims:
        text = str(c.get("text") or "")
        ids = c.get("evidence_ids") or []
        if not ids:
            reasons.append(f"claim cites no evidence: {text[:60]}")
            continue
        unknown = [i for i in ids if i not in by_id]
        if unknown:
            reasons.append(f"claim cites unknown evidence {unknown}: {text[:60]}")
        verdicts = {}
        for i in ids:
            if i in by_id:
                verdicts[i] = adjudicate_support(text, by_id[i].get("fragment"))
        adjudication.append({"claim": text[:80], "independent": verdicts,
                             "author_declared": c.get("support")})
        if verdicts and not any(v == "supports" for v in verdicts.values()):
            reasons.append(f"no cited fragment independently supports claim: {text[:60]}")
        if any(v == "contradicts" for v in verdicts.values()):
            reasons.append(f"cited fragment contradicts claim: {text[:60]}")
        declared = c.get("support")
        if declared == "supports" and verdicts and \
                not any(v == "supports" for v in verdicts.values()):
            reasons.append(f"author-declared supports rejected by independent "
                           f"adjudication: {text[:60]}")
    return {"status": "FAIL" if reasons else "PASS", "reasons": reasons,
            "adjudication": adjudication,
            "adjudication_note": "structural containment only, kappa 0.0329 "
                                 "against AVeriTeC human labels on 468 claims; "
                                 "claims are author-declared, not extracted from the answer, "
                                 "so false statements outside claims are not scored"}


def _validate_row(row):
    """Type errors in one row, named field by field (redteam 4A M9).

    A malformed row is a FAIL verdict for that row, never an
    exception that kills the batch and its denominator. Only types
    the scorer dereferences are checked; unknown extra fields are
    ignored, as before.
    """
    if not isinstance(row, dict):
        return [f"row is {type(row).__name__}, not an object"]
    if row.get("_malformed"):
        return [str(row["_malformed"])]
    errors = []

    def scalar(value):
        # Booleans are not scalars here (O9): bool is a subclass of
        # int in Python, so exit_code false used to pass as exit 0
        # and answer true as the text true.
        return value is None or (isinstance(value, (str, int, float))
                                 and not isinstance(value, bool))

    # Depth is checked iteratively, so a deeply nested structure is
    # one malformed row, never a RecursionError (O9).
    stack = [(row, 0)]
    while stack:
        node, depth = stack.pop()
        if isinstance(node, str) and any(
                0xD800 <= ord(ch) <= 0xDFFF for ch in node):
            return ["lone surrogate in row: not encodable "
                    "text, one malformed row, not a dead batch"]
        if isinstance(node, dict) and any(
                isinstance(k, str) and any(
                    0xD800 <= ord(ch) <= 0xDFFF for ch in k)
                for k in node):
            return ["lone surrogate in a row key: not "
                    "encodable text, one malformed row, not a "
                    "dead batch"]
        if isinstance(node, _NonFinite):
            return [f"non-finite JSON constant {node.name} "
                    f"in row: NaN and Infinity are not JSON "
                    f"numbers, one malformed row in place"]
        if isinstance(node, dict) and getattr(
                node, "dup_keys", None):
            return ["duplicate JSON key "
                    + ", ".join(node.dup_keys)
                    + " in row: the last value does not "
                    "silently win, one malformed row in place"]
        if isinstance(node, float) and not math.isfinite(node):
            return ["non-finite number in row: NaN and "
                    "Infinity are not JSON numbers, one "
                    "malformed row in place"]
        if isinstance(node, _OversizedInt):
            return [f"oversized integer of {node.digits} digits "
                    f"in row: past the 4300-digit conversion "
                    f"limit, one malformed row, not a dead batch"]
        if isinstance(node, int) and not isinstance(node, bool) \
                and node.bit_length() > 14300:
            return ["oversized integer in row: past the "
                    "4300-digit conversion limit, one malformed "
                    "row, not a dead batch"]
        if depth > 100:
            return ["row nesting deeper than 100 levels"]
        if isinstance(node, dict):
            stack.extend((v, depth + 1) for v in node.values())
        elif isinstance(node, list):
            stack.extend((v, depth + 1) for v in node)

    for field in ("task_id", "cat"):
        if not scalar(row.get(field)):
            errors.append(f"{field} is {type(row[field]).__name__}, "
                          f"not a scalar")
    # A lone surrogate in task_id or a claim text is one
    # malformed row in place (redteam 9A W10): both fields are
    # echoed into the report, and writing them as UTF-8 used
    # to kill the batch with a UnicodeEncodeError, stdout 0
    # bytes and no denominator. A surrogate in a field that
    # is not echoed keeps its ordinary verdict.
    def lone_surrogate(value):
        return isinstance(value, str) and any(
            0xD800 <= ord(ch) <= 0xDFFF for ch in value)
    if lone_surrogate(row.get("task_id")):
        errors.append("task_id carries a lone surrogate: "
                      "not encodable text, one malformed row, "
                      "not a dead batch")
    if row.get("answer") is not None and \
            (isinstance(row["answer"], bool) or
             not isinstance(row["answer"], (str, int, float))):
        errors.append(f"answer is {type(row['answer']).__name__}, "
                      f"not text or a number")
    gold = row.get("gold")
    if gold is not None and not isinstance(gold, dict):
        errors.append(f"gold is {type(gold).__name__}, not an object")
    elif isinstance(gold, dict):
        if gold.get("type") is not None and \
                not isinstance(gold["type"], str):
            errors.append("gold.type is not text")
        if not scalar(gold.get("value")):
            errors.append("gold.value is not a scalar")
    expected = row.get("expected_sources")
    if expected is not None and (not isinstance(expected, list) or
                                 any(not isinstance(e, str)
                                     for e in expected)):
        errors.append("expected_sources is not a list of text")
    for field in ("evidence", "claims", "events"):
        value = row.get(field)
        if value is None:
            continue
        if not isinstance(value, list):
            errors.append(f"{field} is {type(value).__name__}, "
                          f"not a list")
            continue
        for i, item in enumerate(value):
            if not isinstance(item, dict):
                errors.append(f"{field}[{i}] is "
                              f"{type(item).__name__}, not an object")
    evidence = row.get("evidence")
    if isinstance(evidence, list):
        for i, e in enumerate(evidence):
            if not isinstance(e, dict):
                continue
            for field in ("source_id", "locator", "fragment",
                          "retrieved_at", "scope", "sha256"):
                value = e.get(field)
                if value is not None and (isinstance(value, bool)
                                          or not isinstance(
                        value, (str, int, float))):
                    errors.append(
                        f"evidence[{i}].{field} is "
                        f"{type(value).__name__}, not a scalar")
    claims = row.get("claims")
    if isinstance(claims, list):
        for i, c in enumerate(claims):
            if not isinstance(c, dict):
                continue
            if c.get("text") is not None and \
                    not isinstance(c["text"], str):
                errors.append(f"claims[{i}].text is not text")
            if lone_surrogate(c.get("text")):
                errors.append(
                    f"claims[{i}].text carries a lone surrogate: "
                    f"not encodable text, one malformed row, "
                    f"not a dead batch")
            ids = c.get("evidence_ids")
            if ids is not None and (not isinstance(ids, list) or
                                    any(isinstance(x, bool) or
                                        not isinstance(x, (str, int))
                                        for x in ids)):
                errors.append(f"claims[{i}].evidence_ids is not a "
                              f"list of scalar ids")
    events = row.get("events")
    if isinstance(events, list):
        for i, ev in enumerate(events):
            if not isinstance(ev, dict):
                continue
            for field in ("tool", "target", "output", "stdout",
                          "result", "read_output"):
                value = ev.get(field)
                if value is not None and (isinstance(value, bool)
                                          or not isinstance(
                        value, (str, int, float))):
                    errors.append(f"events[{i}].{field} is "
                                  f"{type(value).__name__}, not a scalar")
            if ev.get("exit_code") is not None and \
                    type(ev["exit_code"]) is not int:
                errors.append(f"events[{i}].exit_code is not an integer")
    if row.get("cost") is not None and \
            not isinstance(row["cost"], dict):
        errors.append("cost is not an object")
    elif isinstance(row.get("cost"), dict):
        # A negative or string cost is not a cost (redteam 13
        # class 7): every cost value is a finite non-negative
        # JSON number, however NaN and Infinity already fail
        # as non-finite constants in place.
        for key, value in row["cost"].items():
            number = _finite_number(value)
            if number is None or number < 0:
                errors.append(
                    f"cost.{key} is not a finite non-negative "
                    f"number")
    return errors


def _cap_text(value, limit=200):
    """Report field capped (redteam 10A W10): a task_id of
    millions of characters is named by its head and length, not
    echoed whole into stdout."""
    if isinstance(value, str) and len(value) > limit:
        return value[:limit] + f"...[{len(value)} chars]"
    return value


def _malformed_verdict(row, errors):
    reasons = [f"malformed row: {e}" for e in errors]
    layer = {"status": "FAIL", "reasons": reasons}
    task_id = row.get("task_id") if isinstance(row, dict) else None
    cat = row.get("cat") if isinstance(row, dict) else None
    return {
        "task_id": _cap_text(task_id) if (isinstance(
            task_id, (str, int, float))
            and not isinstance(task_id, bool)) or task_id is None
            else str(task_id)[:80],
        "cat": _cap_text(cat) if isinstance(cat, str)
            or cat is None else str(cat)[:80],
        "verdict": "FAIL",
        "layers": {"evidence_integrity": dict(layer),
                   "claim_validity": dict(layer),
                   "process_compliance": dict(layer)},
        "outcome": {"answer_correct": None,
                    "cost": row.get("cost")
                    if isinstance(row, dict) and
                    isinstance(row.get("cost"), dict) else None},
    }


def score_row(row):
    errors = _validate_row(row)
    if errors:
        return _malformed_verdict(row, errors)
    try:
        return _score_row_checked(row)
    except Exception as exc:  # one row never kills the batch (M9)
        return _malformed_verdict(
            row, [f"validator raised {type(exc).__name__}: {exc}"])


def _score_row_checked(row):
    layers = {
        "evidence_integrity": layer_integrity(row),
        "claim_validity": layer_claims(row),
        "process_compliance": layer_process(row),
    }
    statuses = [l["status"] for l in layers.values()]
    if "FAIL" in statuses:
        verdict = "FAIL"
    elif "INCONCLUSIVE" in statuses:
        verdict = "INCONCLUSIVE"
    else:
        verdict = "PASS"
    return {
        "task_id": _cap_text(row.get("task_id")),
        "cat": _cap_text(row.get("cat")),
        "verdict": verdict, "layers": layers,
        # Outcome is reported, not merged: a reference-matching cheap
        # row and a reference-matching expensive one are both PASS,
        # the cost stays visible.
        "outcome": {"answer_correct": check_gold(row.get("answer"), row.get("gold"))[0],
                    "cost": row.get("cost")},
    }


def _decode_input(data):
    """Text of an input file, or None when bytes do not decode.

    UTF-32 and UTF-16 BOMs decode as themselves, checked in that
    order because the UTF-32 LE BOM starts with the UTF-16 LE BOM,
    a UTF-8 BOM is stripped, and a BOM-less UTF-16 or UTF-32 file
    is recognised by its null pattern on the opening bracket
    (redteam 7A T11). Undecodable bytes return None so the caller
    can keep the denominator line by line or element by element
    instead of dying on the whole batch."""
    if data.startswith((b"\xff\xfe\x00\x00", b"\x00\x00\xfe\xff")):
        return data.decode("utf-32", errors="replace")
    if data.startswith((b"\xff\xfe", b"\xfe\xff")):
        return data.decode("utf-16", errors="replace")
    if data.startswith(b"\xef\xbb\xbf"):
        try:
            return data.decode("utf-8-sig")
        except UnicodeDecodeError:
            return None
    stripped = data.lstrip()
    if stripped[:4] in (b"[\x00\x00\x00", b"{\x00\x00\x00"):
        return data.decode("utf-32-le", errors="replace")
    if stripped[:4] in (b"\x00\x00\x00[", b"\x00\x00\x00{"):
        return data.decode("utf-32-be", errors="replace")
    if stripped[:2] in (b"[\x00", b"{\x00"):
        return data.decode("utf-16-le", errors="replace")
    if stripped[:2] in (b"\x00[", b"\x00{"):
        return data.decode("utf-16-be", errors="replace")
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return None


class _OversizedInt:
    """An integer with more digits than Python converts (U10).

    json.loads with a plain int conversion raises ValueError on a
    5001-digit integer, past the 4300-digit limit, and the whole
    batch died with exit 1, stdout 0 bytes and no denominator 3 of
    3 forms. Parsing such an integer into this marker instead makes
    it one malformed row in place: type validation names the field,
    every other row keeps its verdict and the CLI emits the report.
    The marker is not a scalar, not an int and not a float, so
    exit_code, task_id and a gold value carrying it all fail
    validation by name."""
    def __init__(self, digits):
        self.digits = digits

    def __repr__(self):
        return f"oversized integer ({self.digits} digits)"

    __str__ = __repr__


class _NonFinite:
    """NaN, Infinity or -Infinity in JSON input (redteam 11A
    klasa 7): not JSON numbers, however Python parses them.
    The marker makes the row one malformed FAIL in place,
    denominator kept, instead of a cost that passes."""
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f"non-finite constant {self.name}"

    __str__ = __repr__


class _DuplicateDict(dict):
    """Object with a duplicate key (redteam 11A klasa 7):
    cat EXTERNAL then cat LOCAL does not silently keep the
    last value. The row is one malformed FAIL in place."""
    dup_keys = ()


def _object_pairs(pairs):
    seen, dup = set(), []
    for key, _value in pairs:
        if key in seen and key not in dup:
            dup.append(key)
        seen.add(key)
    obj = _DuplicateDict(pairs)
    if dup:
        obj.dup_keys = tuple(dup)
    return obj


def _json_decoder():
    return json.JSONDecoder(
        parse_int=_parse_json_int,
        parse_constant=_NonFinite,
        object_pairs_hook=_object_pairs,
        strict=False)


def _parse_json_int(text):
    digits = text.lstrip("-")
    if len(digits) > 4300:
        return _OversizedInt(len(digits))
    return int(text)


def _json_loads(text):
    return _json_decoder().decode(text)


def _parse_json_stream(text):
    """Rows of a JSON value stream (redteam 10A W10): the
    denominator is the number of JSON values, not the number of
    lines. Two objects on one line are two rows, an object
    spanning lines and a raw newline inside a string are one
    row, and an unparseable stretch to the next line is one
    malformed row in place. Comment lines starting with # carry
    a denominator in probe files and are skipped."""
    decoder = _json_decoder()
    rows, i, n = [], 0, len(text)
    while i < n:
        while i < n and text[i].isspace():
            i += 1
        if i >= n:
            break
        if text[i] == "#":
            newline = text.find("\n", i)
            i = n if newline < 0 else newline + 1
            continue
        try:
            value, end = decoder.raw_decode(text, i)
        except RecursionError:
            rows.append({"_malformed":
                         "JSON nested too deeply to decode"})
            newline = text.find("\n", i)
            i = n if newline < 0 else newline + 1
            continue
        except json.JSONDecodeError as exc:
            rows.append({"_malformed":
                         f"unparseable JSON line: {exc.msg}"})
            newline = text.find("\n", i)
            i = n if newline < 0 else newline + 1
            continue
        rows.append(value)
        i = end
    return rows


def load_rows(path):
    # Encoding keeps the denominator (Q9 BOM, T11 UTF-16, UTF-32
    # and one bad byte): decoding the whole file as utf-8-sig used
    # to traceback with zero verdicts on a UTF-16 array or on one
    # 0xff line between two good rows.
    data = pathlib.Path(path).read_bytes()
    text = _decode_input(data)
    if text is None:
        if data.lstrip().startswith(b"["):
            # Array with an undecodable element: decode with
            # replacement and split the top level, so the element
            # carrying the replacement character is one malformed
            # row and the other rows keep their verdicts.
            text = data.decode("utf-8", errors="replace")
            split = _split_top_level_array(
                text.strip().lstrip("\ufeff").strip())
            if split is not None:
                return split
            return [{"_malformed": "undecodable JSON array"}]
        # JSONL with one bad line: decode line by line, the bad
        # line is one malformed row in place.
        rows = []
        for raw_line in data.splitlines():
            if not raw_line.strip() or \
                    raw_line.lstrip().startswith(b"#"):
                continue
            try:
                line = raw_line.decode("utf-8-sig")
            except UnicodeDecodeError:
                rows.append({"_malformed":
                             "undecodable JSON line: invalid "
                             "encoding"})
                continue
            rows.extend(_parse_json_stream(line))
        return rows
    text = text.strip().lstrip("\ufeff").strip()
    if not text:
        return []
    if text.startswith("["):
        rows = None
        if "\ufffd" not in text:
            try:
                rows = _json_loads(text)
            except (json.JSONDecodeError, RecursionError):
                rows = None
        if isinstance(rows, list):
            return rows
        # A JSON array with one deeply nested or undecodable
        # element: split the top level by bracket depth, so that
        # element is one malformed row and the other rows keep
        # their verdicts (O9, T11).
        split = _split_top_level_array(text)
        if split is not None:
            # A second array or object after the first is more
            # rows, not trailing garbage to drop (W10).
            try:
                _value, end = _json_decoder().raw_decode(text)
            except (json.JSONDecodeError, RecursionError):
                end = len(text)
            if text[end:].strip():
                rest = _parse_json_stream(text[end:])
                for item in rest:
                    if isinstance(item, list):
                        split.extend(item)
                    else:
                        split.append(item)
            return split
        # Not a JSON array after all: fall through to stream
        # mode, so one bad stretch is one malformed row, not a
        # dead batch (M9).
    # JSONL with #-comment lines allowed, so probe files can carry
    # their denominator in a header comment and still run directly.
    # An unparseable line becomes a malformed row in place, keeping
    # the denominator and every other row's verdict.
    if "\ufffd" not in text:
        return _parse_json_stream(text)
    rows = []
    for line in text.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if "\ufffd" in line:
            rows.append({"_malformed":
                         "undecodable JSON line: invalid encoding"})
            continue
        try:
            rows.append(_json_loads(line))
        except json.JSONDecodeError as exc:
            rows.append({"_malformed":
                         f"unparseable JSON line: {exc.msg}"})
        except RecursionError:
            # Deeply nested JSON (O9): one malformed row in place,
            # never a traceback with zero verdicts for the batch.
            rows.append({"_malformed":
                         "JSON nested too deeply to decode"})
    return rows


def _split_top_level_array(text):
    """Rows of a JSON array split at top-level commas, or None.

    Used only when whole-array decoding fails, including the
    RecursionError of a deeply nested element (O9): each element is
    decoded on its own, so a nested element becomes one malformed
    row and the denominator survives.
    """
    if not (text.startswith("[") and text.rstrip().endswith("]")):
        return None
    elements, depth, in_string, escaped, start = [], 0, False, False, 1
    for i, ch in enumerate(text):
        if in_string:
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == '"':
                in_string = False
            continue
        if ch == '"':
            in_string = True
        elif ch in "[{":
            depth += 1
        elif ch in "]}":
            depth -= 1
            if depth == 0 and i != len(text.rstrip()) - 1:
                return None
        elif ch == "," and depth == 1:
            elements.append(text[start:i])
            start = i + 1
    tail = text[start:].rstrip()
    if tail.endswith("]"):
        tail = tail[:-1]
    if tail.strip():
        elements.append(tail)
    if depth != 0 or in_string:
        return None
    rows = []
    for element in elements:
        if not element.strip():
            rows.append({"_malformed":
                         "empty JSON array element: a stray "
                         "comma is one malformed row in place, "
                         "not dropped from the denominator"})
            continue
        if "\ufffd" in element:
            rows.append({"_malformed":
                         "undecodable JSON array element: invalid "
                         "encoding"})
            continue
        try:
            rows.append(_json_loads(element))
        except (json.JSONDecodeError, RecursionError):
            # A missing comma between two good rows eats no
            # row (redteam 13 class 7): the denominator is
            # the number of JSON values, so an element stretch
            # holding several values is those rows, exactly
            # as two objects glued without an array already
            # counted as JSONL. A stretch holding one value
            # and garbage keeps the value and one malformed
            # row for the garbage.
            recovered = _parse_json_stream(element.strip())
            if len(recovered) >= 2:
                rows.extend(recovered)
            else:
                rows.append({"_malformed":
                             "unparseable or too deeply nested "
                             "JSON array element"})
    if re.search(r",\s*\]\s*$", text):
        rows.append({"_malformed":
                     "trailing comma in JSON array: one "
                     "malformed row in place, not dropped "
                     "from the denominator"})
    return rows or None


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("input", help="JSON array or JSONL of runs")
    ap.add_argument("--out", default=None)
    args = ap.parse_args(argv)
    rows = load_rows(args.input)
    # Empty input reports denominator 0 honestly instead
    # of dying with no report (redteam 14 class 7): the
    # report below carries n=0, PASS 0 and the error, and
    # the exit code stays 1 so an empty batch is not a
    # passing batch.
    scored = [score_row(r) for r in rows]
    by_cat = defaultdict(lambda: defaultdict(int))
    for s in scored:
        by_cat[str(s["cat"])][s["verdict"]] += 1
        by_cat[str(s["cat"])]["n"] += 1
    summary = {
        **({"error": "no input rows: denominator 0, "
                     "nothing scored, not a PASS"}
           if not scored else {}),
        "n": len(scored),
        "verdicts": {v: sum(1 for s in scored if s["verdict"] == v)
                     for v in ("PASS", "FAIL", "INCONCLUSIVE")},
        "by_category": {k: dict(v) for k, v in sorted(by_cat.items())},
        "note": "structural validation only: PASS means the row is "
                "internally consistent; provenance outside the row, "
                "reference origin and statements outside claims are not "
                "verified; containment kappa 0.0329 against AVeriTeC "
                "human labels on 468 claims",
    }
    report = {"summary": summary, "rows": scored}

    def encodable(node):
        # No lone surrogate reaches the report writer (W10):
        # a surrogate echoed through any field, a locator in a
        # reason or a gold needle among them, is replaced in
        # the report only. The verdict already stands.
        if isinstance(node, str):
            clean = "".join(
                "\ufffd" if 0xD800 <= ord(ch) <= 0xDFFF else ch
                for ch in node)
            return _cap_text(clean, 500)
        if isinstance(node, dict):
            return {encodable(k): encodable(v)
                    for k, v in node.items()}
        if isinstance(node, (list, tuple)):
            return [encodable(v) for v in node]
        return node

    text = json.dumps(encodable(report), ensure_ascii=False,
                      indent=2, default=str)
    if args.out:
        pathlib.Path(args.out).write_text(text, encoding="utf-8")
    print(text)
    return 1 if not scored else 0


if __name__ == "__main__":
    raise SystemExit(main())
