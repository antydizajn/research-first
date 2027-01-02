# Professional standards audit A: research-first package

Date: 2027-01-02. Scope checked: the package as then scoped (61 files, `sha256sum -c MANIFEST.sha256` passes), `paper/manuscript.md` (38,564 words), `paper/manuscript-pl.md` (37,138 words), both READMEs, `CITATION.cff`, `LICENSE.md`. Standards checked at primary sources on 2027-01-02, listed at the end. This audit was written outside the package against that 61-file scope; it is integrated into the repository root in package 2027-01-02-r7, whose manifest covers 77 files. The audit scope above stays the scope that was checked.

## Verdict first

The package is stronger than a typical submission on limitations, denominators, claim weakening and version hashing. It is not submittable to NeurIPS, ICLR, ARR/ACL or a Nature Portfolio journal in its current form, for one structural reason and several mechanical ones.

Structural: Gniewka as co-author. COPE, ICMJE, Springer Nature / Nature Portfolio, ACL and arXiv all state the same rule in their own words: an AI system cannot be listed as an author, because authorship carries accountability, final approval, conflict-of-interest declaration and copyright or licence agreement, which a non-legal entity cannot give. ICLR 2026 requires disclosure of any LLM use and a human author for accountability even in the extreme case of an LLM producing the whole research. This is not a formatting gap. Paulina has two coherent routes and cannot have both at once:

- Route 1, keep the 2026-12-29 decision "Paulina i Gniewka razem": self-deposit only (GitHub, Zenodo record, own site). No venue above will accept the byline as it stands. Zenodo accepts deposits without peer review, so a DOI there proves deposit, not acceptance.
- Route 2, venue submission: Paulina Janowska as sole human author, Gniewka moved to a full AI-use disclosure in Methods and Acknowledgements naming the system, its role in search, drafting, code and review, and Paulina taking responsibility for every claim and reference. That contradicts the recorded authorship decision, so it needs a new explicit decision by Paulina, recorded the same way.

Mechanical gaps are listed below. None of them is fixed by more prose inside the current 38,564-word manuscript. The professional form is a short paper plus appendix plus checklist, not a longer manuscript.

## What each standard actually requires

### NeurIPS (Paper Checklist, 16 items, desk reject if missing)

Claims in abstract and introduction must match results and scope, with assumptions and limitations stated. Separate Limitations section encouraged. Reproducibility: some reasonable avenue is required, code release is not. Open access to data and code with exact command and environment, or an honest "no" with justification; "no" or "n/a" alone is not grounds for rejection. Experimental setting and hyperparameter selection. Error bars or confidence intervals, defined, with method and assumptions. Compute resources per experiment and in total, including preliminary or failed runs. Code of Ethics conformance. Broader impacts, positive and negative, with mitigations. Safeguards for high-risk release. Licences of existing assets cited with version and licence name. New assets documented with structured templates, consent stated. Crowdsourcing and human subjects: full instructions, screenshots, compensation, at least minimum wage in the authors' country. IRB or equivalent approval stated where applicable. LLM usage declared when it is an important, original or non-standard component of the core methods; writing-only use need not be declared there. Checklist answers are published with the paper.

### ICLR 2026 (Author Guide and LLM policy)

Double blind, 9 pages main text at submission, 10 at camera ready. Ethics statement recommended, up to 1 page outside the limit: human subjects, dataset release, harmful applications, conflicts of interest and sponsorship, bias, privacy, legal compliance, IRB. Reproducibility statement recommended before references, pointing to paper, appendix and supplement. LLM policy 1: any LLM use must be disclosed, in the paper text and in the submission form. Policy 2: authors and reviewers are ultimately responsible; a substantial falsehood, plagiarism or misrepresentation from an LLM is a Code of Ethics violation by the human authors. Undisclosed extensive LLM use and hallucinated references are desk-reject grounds, decided on concrete evidence identified by area chairs, not on detector output alone.

### ACL Rolling Review / ACL (Responsible NLP Checklist, sections A to E)

A, mandatory for all: limitations described, potential risks discussed. B, artifacts used or created: creators cited, licence or terms discussed, intended use and compatibility, check for identifying or offensive content and anonymisation, documentation of coverage, statistics such as example counts and splits. C, computational experiments: parameter counts, total computational budget such as GPU hours and infrastructure, experimental setup including hyperparameter search, descriptive statistics and whether max, mean or single run, implementation and settings of existing packages. D, human annotators or subjects: full instructions, recruitment and payment and its adequacy, consent, demographic and geographic characteristics. E, AI assistants used in research, coding or writing: disclosed. Limitations section is required and sits outside the page limit with ethics, references and appendices. ACL Publication Ethics Policy (approved 2024-06-15, updated 2025): authorship follows the four Vancouver/ICMJE criteria, generative AI may not be listed as an author, use to create content must be fully disclosed in Acknowledgements, for example "Section 3 was written with inputs from ChatGPT". ARR from October 2026: submission caps, qualified service contributor, complete OpenReview profiles with ORCID, affiliation and career status for all authors, desk rejection for violations including fabricated citations. Fabricated or unchecked references are a named desk-reject cause in the ARR author checklist.

### Nature Portfolio / Springer Nature

LLMs do not satisfy authorship criteria and cannot be listed as authors; use must be documented in Methods, or Acknowledgements where there is no Methods section; AI-assisted copy editing alone need not be declared. Competing interests, financial and non-financial, declared in the text and in the submission system, including a declaration that none exist. Funding statement. Author contributions specified per author. Data availability statement is a condition of publication for original research: conditions of access to the minimum dataset needed to interpret, verify and extend the research, restrictions disclosed at submission and in the manuscript; code availability statement where code is discussed. Corresponding author ORCID. Corrections, retractions and duplicate-publication policies apply. Generative AI images are currently not permitted.

### COPE and ICMJE (authorship and AI)

COPE position statement "Authorship and AI tools" (2023, DOI 10.24318/cCVRZBms): AI tools cannot be listed as an author; they cannot take responsibility, assert presence or absence of conflicts, or manage copyright and licence agreements. Authors using AI in writing, images, or data collection and analysis must disclose how and which tool, in Materials and Methods or similar. Human authors are fully responsible and liable for breaches. ICMJE Recommendations (updated January 2026): do not list or cite AI as author; disclose use at submission, in the cover letter and in the work, writing assistance in Acknowledgements, data collection, analysis or figure generation in Methods; humans must ensure attribution, permissions and no plagiarism, including in AI-produced text and images; AI-generated material is not acceptable as a primary source; nondisclosure may be misconduct. ICMJE authorship needs all four criteria, including final approval and accountability.

### arXiv (Cornell, moderation, not peer review)

Moderation is not peer review and gives no feedback. Submissions must be self-contained, of scholarly interest, original, novel and significant, in professional form with sections, figures, tables and references carefully prepared, neutral tone. Generative AI language tools should not be listed as an author; significant use of sophisticated tools, including text-to-text generative AI, must be reported consistent with subject standards; signing authors take full responsibility for errors, plagiarism and incorrect references. Endorsement is required before a first submission to a category; institutional email plus claimed prior papers can endorse automatically, otherwise personal endorsement from an established arXiv author. Submission grants arXiv a non-exclusive, perpetual, irrevocable, royalty-free licence; versions are permanent, replacements create new versions and do not erase the original. Rate limits announced from 2026-10-01: up to two submissions per calendar month and three active at a time, with AI use permitted when disclosed and standards met.

### Zenodo (CERN, operated with OpenAIRE, DOIs via DataCite)

General-purpose repository, all fields and artifact types, any lifecycle stage, no peer review and no content review. Every published record gets a DOI registered through DataCite. First publication registers a version DOI for that exact version and a concept DOI for all versions; cite the version DOI for exact bytes, the concept DOI only for the work in general. Metadata is CC0 and harvestable; files need a licence chosen by the depositor; public, restricted and embargoed access exist. Records are retained for the lifetime of the repository, tied to the lifetime of CERN, with bit-level preservation, multiple copies and checksum checks; format readability over decades is not promised. Files are meant to stay fixed after publication, minor corrections within 30 days, substantial change means a new version with a new version DOI. A DOI can be reserved in draft so it can be printed inside the files. Withdrawal is exceptional and the DOI and URL are retained as a tombstone.

## Gap list against this package

### P0, blocks every venue route

1. AI co-author byline in manuscript, READMEs, `CITATION.cff` and `LICENSE.md`. Fails COPE, ICMJE, Nature Portfolio, ACL and arXiv authorship rules, and ICLR accountability. Fix is Route 1 or Route 2 above, decided by Paulina. No wording tweak fixes it.
2. No short paper. 38,564 words EN is roughly four to five times a 9-page ICLR or NeurIPS main text. There is no PDF, no LaTeX, no anonymised version, no page-limited cut with appendix. Fix: write an 8 to 9 page paper (problem, method, two experiments, limitations, ethics, reproducibility, LLM disclosure) and move sections 9 to 19 material to appendix and supplement. The long manuscript can stay as the deposit record.
3. Code and data are outside the package. README states most results need records beside the package; experiment folders sit under `q0-experiment/` outside the manifest. NeurIPS item 4 and 5, ARR section B and C, and Nature data and code availability all fail on the package alone. Fix: one archived supplement with code, task lists, prompts, scoring scripts, raw outputs, environment file and exact commands, deposited with its own version DOI, cited from the paper. State plainly which numbers recompute from the supplement and which do not.
4. No filled checklist. No NeurIPS 16-item checklist, no ARR Responsible NLP Checklist A to E, no ICLR ethics and reproducibility statements as named sections. Fix: fill both checklists honestly, "no" with justification where true, and add the two ICLR statements. The manuscript already contains most answers scattered across sections 8, 12 and 19; the gap is form and findability, not only content.

### P1, required declarations missing as named sections

5. No competing interests statement, no funding statement. The manuscript mentions 0 sales and 0 customers, which is a market claim, not a declaration. Nature and ICLR require the declaration even when the answer is none. Fix: two short named sections, signed by the human author.
6. No author contributions in CRediT-like form, no affiliation, no corresponding author, no ORCID. Contributions section exists but assigns work narratively and leaves sentence-level assignment incomplete, which is honest and still not the form venues and indexes parse. ARR now requires ORCID and complete OpenReview profiles. Fix: affiliation or "independent researcher, Poznan", corresponding email, ORCID for Paulina, contribution roles per person and per AI system in the disclosure.
7. Human-subjects reporting incomplete in the package. Two blind surveys are reported with 0 usable labels, apart from 28 and 3 marked test ratings excluded from export and analysis, recruited people 0 for the proposed study. NeurIPS items 14 and 15 and ARR section D ask for full participant instructions, screenshots, recruitment, compensation, consent, demographics and IRB or equivalent, or an explicit statement why approval was not required. Fix: deposit the survey instrument and instructions, state consent text, compensation (including "none, and why"), data protection basis, and the ethics-review position. Do not invent an approval that does not exist.
8. Compute and cost unmeasured. Token and money cost are stated unmeasured; tool calls are reported as at least 275 for one set. NeurIPS item 8 and ARR C1 ask compute per experiment and in total, including failed and preliminary runs. Fix: report model names and versions, dates of access, tool-call counts per arm, token counts where logs exist, and mark the rest unmeasured with the reason. A cost claim cannot stand on unmeasured cost; the manuscript already drops it, keep it dropped.
9. Broader impacts and safeguards not a named section. Risks are discussed as method failure, not as societal impact: a research-first norm sold as a service, false confidence from gate PASS labels, interceptor false blocks (61 of 72 in version 2), and misuse of adversarial-review theatre. NeurIPS items 10 and 11 and ARR A2 want that named. Fix: one section, positive and negative, with mitigations already in place (denominators, hash-bound verdicts, no PASS claimed for current bytes).
10. References carry reading gaps. Several cited works are read from title and abstract only, figures from captions only, one aggregate irreproducible, reading status disputed. ARR desk-rejects fabricated citations and expects references checked and supporting the claims cited. The gaps are disclosed, which is better than hiding them, and a reviewer will still ask why load-bearing claims rest on unread papers. Fix: read the load-bearing papers in full or downgrade the claims that rest on them; keep the gap notes only where the claim is correspondingly weak. Verify every reference exists with venue, year and DOI or arXiv version, and cite the published version where one exists, as already done for Araujo et al., EMNLP 2025, DOI 10.18653/v1/2025.emnlp-main.1364.

### P2, deposit and citation hygiene

11. No DOI yet, citation by GitHub commit plus manifest hash. That is internally consistent and weaker than a version DOI. Zenodo fix: reserve DOI in draft, print it in the manuscript, deposit the exact 77 package files plus supplement, cite version DOI for exact bytes and concept DOI for the work, set resource type, creators, keywords, related identifiers (GitHub repo, later arXiv ID if any), and language EN and PL. Metadata will be CC0 whatever the file licence is; say so in the record description so nobody mistakes metadata reuse for text reuse.
12. Licence split does not map onto one Zenodo licence field or one arXiv licence choice. Text CC BY-NC-ND 4.0, code MIT OR Apache-2.0, logo reserved. Zenodo records take a licence per record in practice, so deposit text package and code supplement as two related records with their own licences, or state the split in the description and pick the most restrictive licence for the record. ND also blocks distribution of translations and adaptations by others, which sits oddly next to a bilingual article that invites checking; that is Paulina's choice, recorded, and reviewers may read ND plus NC as a reuse restriction to note, not a defect to hide. arXiv submission needs a licence grant to arXiv and a chosen distribution licence; check compatibility before submitting, not after.
13. `CITATION.cff` export drops alias and notes, and with them the AI disclosure, version and hash. The file itself warns about this. Fix for indexes: add `date-released` only when a real record deposit exists, add ORCID and affiliation for Paulina, add DOI field after Zenodo, and keep the warning. An exported citation alone must not be treated as complete; the package already says this.
14. Abstract is honest and overloaded. It carries two experiments, three label checks, interceptor numbers, freeze status, cost and a GPT review score in one block. NeurIPS item 1 wants claims matching scope in abstract and introduction; the numbers match, the readability does not. Fix in the short paper: abstract states question, method, main result with denominator, main limitation, in that order. Move kappa detail to results.
15. Bilingual equality is a self-imposed standard no venue checks, and it doubles maintenance. Keep it for the deposit record. For a venue, submit EN only and cite the PL version as a translation deposit, or the pair will drift under revision deadlines.

## What already meets or beats the standard

- Limitations and claim ledger (section 8, C1 to C12) with statuses, denominators beside numbers, intervals with scope, and claims weakened or dropped. That is NeurIPS items 1, 2 and 7 and ARR A1 in substance.
- Negative results reported without ordering advantage claimed: research 42 of 64 against prose 41 of 64 and persona and generic 43 of 64, frozen 10-point margin missed. No efficacy claim for the ordering.
- Surrogate labels named as surrogate, human labels of own answers stated as 0, ready human labels scoped to the component they check. That is the disclosure ARR section B and D and NeurIPS item 14 are trying to force.
- Licence of datasets named, dataset text not redistributed, third-party material carved out. NeurIPS item 12 in substance.
- Version discipline: manifest hashes, exact-version citation instruction, no gate PASS claimed for current hashes, consent distinguished from PASS. Stronger than arXiv versioning practice and ready for Zenodo version DOI citation.
- AI disclosure is explicit and repeated across surfaces, with the export-drop risk named. Disclosure quality is not the problem; the byline is.

## Recommended order of work

1. Paulina decides Route 1 or Route 2. Everything else depends on it.
2. Deposit supplement (code, data, prompts, scoring, environment, commands) as its own record with version DOI; link it from README and manuscript.
3. Add named declarations: competing interests, funding, contributions, affiliation, corresponding author, ORCID, ethics and human-subjects position, broader impacts, data and code availability.
4. Fill NeurIPS checklist and ARR Responsible NLP Checklist honestly; add ICLR ethics and reproducibility statements.
5. Write the 8 to 9 page EN paper plus appendix; keep the long bilingual manuscript as deposit record.
6. Zenodo deposit of exact bytes with reserved DOI printed inside; cite version DOI, keep concept DOI for the work.
7. arXiv only after Route 2, endorsement secured, licence checked, and the text cut to a self-contained research article with neutral tone. Moderation is not peer review and an arXiv ID must never be presented as acceptance.

## Primary sources

- NeurIPS Paper Checklist Guidelines: https://neurips.cc/public/guides/PaperChecklist
- ICLR 2026 Author Guide: https://iclr.cc/Conferences/2026/AuthorGuide
- ICLR LLM usage policy FAQ: https://iclr.cc/FAQ
- ICLR 2026 response to LLM-generated papers and reviews: https://blog.iclr.cc/2025/11/19/iclr-2026-response-to-llm-generated-papers-and-reviews/
- ACL Rolling Review call for papers: https://aclrollingreview.org/cfp
- ACL Rolling Review author guidelines: https://aclrollingreview.org/authors
- ACL Rolling Review author checklist: https://aclrollingreview.org/authorchecklist
- Responsible NLP Checklist as published appendix, EMNLP 2025: https://aclrollingreview.org/responsible-nlp-checklist-appendices
- ACL Policy on Publication Ethics: https://www.aclweb.org/adminwiki/index.php/ACL_Policy_on_Publication_Ethics
- Nature Portfolio editorial policies, example journal page: https://www.nature.com/nrn/editorial-policies
- Springer Nature AI authorship policy summary: https://www.nature.com/commssustain/submit/policy
- COPE, Authorship and AI tools: https://publicationethics.org/guidance/cope-position/authorship-and-ai-tools
- ICMJE, Use of Artificial Intelligence in Publishing: https://www.icmje.org/recommendations/browse/artificial-intelligence/
- ICMJE, Defining the Role of Authors and Contributors: https://www.icmje.org/recommendations/browse/roles-and-responsibilities/defining-the-role-of-authors-and-contributors.html
- arXiv content moderation: https://info.arxiv.org/help/moderation/index.html
- arXiv submission agreement: https://info.arxiv.org/help/policies/submission_agreement.html
- arXiv endorsement: https://info.arxiv.org/help/endorsement.html
- arXiv generative AI policy announcement, Kat Boboris, 2023-01-31: https://blog.arxiv.org/2023/01/31/arxiv-announces-new-policy-on-chatgpt-and-similar-tools/
- Zenodo record practice summarised from Zenodo policies, secondary guide used because the policies page itself was not returned by search on 2027-01-02: https://open-access-button.org/guides/guide-to-zenodo

---

# Audyt standardów profesjonalnych A: pakiet research-first (streszczenie PL)

Data: 2027-01-02. Sprawdzony zakres: pakiet w ówczesnym zakresie (61 plików, `sha256sum -c MANIFEST.sha256` przechodzi), manuskrypt EN 38 564 słowa, manuskrypt PL 37 138 słów, oba README, `CITATION.cff`, `LICENSE.md`. Standardy sprawdzone u źródeł pierwotnych, lista na końcu części EN. Audyt powstał poza pakietem wobec tego zakresu 61 plików; zintegrowany w korzeniu repozytorium w pakiecie 2027-01-02-r7, którego manifest pokrywa 77 plików. Zakres audytu powyżej zostaje zakresem sprawdzonym.

## Werdykt

Pakiet jest mocniejszy niż typowe zgłoszenie w ograniczeniach, mianownikach, osłabianiu twierdzeń i hashach wersji. W obecnej formie nie nadaje się do zgłoszenia na NeurIPS, ICLR, ARR/ACL ani do czasopisma Nature Portfolio. Powód strukturalny jest jeden, mechanicznych jest kilka.

Strukturalny: Gniewka jako współautorka. COPE, ICMJE, Springer Nature i Nature Portfolio, ACL oraz arXiv mówią to samo własnymi słowami: systemu AI nie wolno wpisać jako autorki ani autora, bo autorstwo niesie odpowiedzialność, akceptację finalnej wersji, deklarację konfliktu interesów i zgodę na licencję, a podmiot niebędący osobą prawną tego nie da. ICLR 2026 wymaga ujawnienia każdego użycia LLM i ludzkiej autorki odpowiedzialnej nawet wtedy, gdy LLM zrobiłby całe badanie. To nie jest luka formatowania. Paulina ma dwie spójne drogi i nie może mieć obu naraz:

- Droga 1, decyzja z 2026-12-29 „Paulina i Gniewka razem” zostaje: tylko depozyt własny, GitHub, rekord Zenodo, własna strona. Żadne z powyższych miejsc nie przyjmie takiego podpisu. Zenodo przyjmuje depozyty bez recenzji, więc DOI dowodzi depozytu, nie przyjęcia.
- Droga 2, zgłoszenie do miejsca recenzowanego: Paulina Janowska jako jedyna ludzka autorka, Gniewka przeniesiona do pełnego ujawnienia użycia AI w metodach i podziękowaniach, z nazwą systemu i rolą w wyszukiwaniu, pisaniu, kodzie i przeglądzie, a Paulina odpowiada za każde twierdzenie i każdy przypis. To przeczy zapisanej decyzji o autorstwie, więc wymaga nowej wyraźnej decyzji Pauliny, zapisanej tak samo.

## Luki

P0, blokują każdą drogę recenzowaną:

1. Podpis współautorki AI w manuskrypcie, README, `CITATION.cff` i `LICENSE.md`. Łamie zasady autorstwa COPE, ICMJE, Nature Portfolio, ACL i arXiv oraz odpowiedzialność ICLR. Naprawia to tylko decyzja drogi 1 albo 2.
2. Brak krótkiego artykułu. 38 564 słowa EN to około cztery do pięciu razy limit 9 stron ICLR albo NeurIPS. Brak PDF, LaTeX, wersji anonimowej i cięcia z apendyksem. Naprawa: artykuł 8 do 9 stron plus apendyks i suplement, długi manuskrypt zostaje zapisem depozytowym.
3. Kod i dane poza pakietem. README samo mówi, że większość wyników wymaga zapisów obok pakietu, a foldery eksperymentów leżą poza manifestem. NeurIPS punkty 4 i 5, ARR sekcje B i C oraz dostępność danych i kodu w Nature padają na samym pakiecie. Naprawa: jeden zarchiwizowany suplement z kodem, listą zadań, promptami, skryptami oceny, surowymi wyjściami, środowiskiem i dokładnymi komendami, z własnym DOI wersji.
4. Brak wypełnionych checklist. Brak checklisty NeurIPS 16 punktów, checklisty ARR A do E i nazwanych oświadczeń etyki i reprodukowalności ICLR. Treść w większości jest w sekcjach 8, 12 i 19, brakuje formy i znajdowalności.

P1, brakujące deklaracje jako nazwane sekcje:

5. Brak deklaracji konfliktu interesów i finansowania. „0 sprzedaży i 0 klientów” to twierdzenie rynkowe, nie deklaracja. Nature i ICLR wymagają deklaracji także przy odpowiedzi „brak”.
6. Brak wkładu autorek w formie CRediT, afiliacji, autorki korespondencyjnej i ORCID. ARR wymaga teraz ORCID i kompletnych profili OpenReview.
7. Raportowanie badań z ludźmi niepełne w pakiecie. Dwie ankiety z 0 użytecznych etykiet poza 28 i 3 oznaczonymi ocenami testowymi wyłączonymi z eksportu i analizy, rekrutacja 0 osób do proponowanego badania. NeurIPS punkty 14 i 15 oraz ARR sekcja D pytają o pełne instrukcje dla uczestniczek, rekrutację, wynagrodzenie, zgodę, demografię i zgodę komisji etyki albo wyraźne stwierdzenie, dlaczego nie była wymagana. Nie wymyślać zgody, której nie ma.
8. Koszt obliczeń niezmierzony. Tokeny i pieniądze nazwane niezmierzonymi, wywołania narzędzi co najmniej 275 dla jednego zestawu. NeurIPS punkt 8 i ARR C1 pytają o koszt per eksperyment i łącznie, z próbami nieudanymi. Twierdzenie o koszcie na niezmierzonym koszcie stać nie może i manuskrypt już je zdejmuje, niech zdjęte zostanie.
9. Brak nazwanej sekcji szerszego wpływu i zabezpieczeń: fałszywa pewność z etykiet PASS bramki, fałszywe blokady interceptora 61 na 72 w wersji 2, teatr przeglądu adwersarialnego. NeurIPS punkty 10 i 11 oraz ARR A2 chcą tego nazwanego.
10. Przypisy z lukami lektury. Część prac czytana tylko z tytułu i abstraktu, figury z podpisów, jeden agregat nieodtwarzalny, status lektury sporny. ARR odrzuca zmyślone cytowania i oczekuje przypisów sprawdzonych. Luki są ujawnione, co jest lepsze niż ukrywanie, a recenzentka i tak zapyta, czemu twierdzenia nośne stoją na nieczytanych pracach. Naprawa: doczytać nośne prace w całości albo osłabić twierdzenia, które na nich stoją.

P2, higiena depozytu i cytowania:

11. Brak DOI, cytowanie commitem GitHuba i hashem manifestu. Spójne wewnętrznie i słabsze niż DOI wersji. Naprawa Zenodo: zarezerwować DOI w szkicu, wydrukować go w manuskrypcie, zdeponować dokładne 77 plików pakietu plus suplement, cytować DOI wersji dla dokładnych bajtów i DOI koncepcji dla dzieła. Metadane Zenodo są CC0 niezależnie od licencji plików, powiedzieć to w opisie rekordu.
12. Podział licencji nie mieści się w jednym polu licencji Zenodo ani w jednym wyborze licencji arXiv. Tekst CC BY-NC-ND 4.0, kod MIT OR Apache-2.0, logo zastrzeżone. Naprawa: dwa powiązane rekordy, tekst i kod, każdy ze swoją licencją, albo opis podziału i licencja najbardziej restrykcyjna dla rekordu. ND blokuje też rozpowszechnianie tłumaczeń przez innych, co stoi dziwnie obok artykułu dwujęzycznego; to wybór Pauliny, zapisany.
13. Eksport `CITATION.cff` gubi alias i notes, a z nimi ujawnienie AI, wersję i hash. Plik sam przed tym ostrzega. Naprawa: ORCID i afiliacja Pauliny, pole DOI po depozycie Zenodo, `date-released` dopiero przy prawdziwym depozycie rekordu.
14. Abstrakt uczciwy i przeładowany. W krótkim artykule: pytanie, metoda, główny wynik z mianownikiem, główne ograniczenie, w tej kolejności.
15. Równość dwujęzyczna to standard własny, którego żadne miejsce recenzowane nie sprawdza, a podwaja utrzymanie. Zostawić dla zapisu depozytowego, do zgłoszenia wysłać samo EN.

## Co już spełnia albo przewyższa standard

- Ograniczenia i spis twierdzeń C1 do C12 ze statusami, mianowniki przy liczbach, przedziały z zakresem, twierdzenia osłabiane i zdejmowane. To NeurIPS 1, 2 i 7 oraz ARR A1 w treści.
- Wyniki negatywne bez twierdzenia przewagi kolejności: research 42 na 64, prose 41 na 64, persona i generic 43 na 64, zamrożony margines 10 punktów procentowych chybiony.
- Etykiety zastępcze nazwane zastępczymi, ludzkie etykiety własnych odpowiedzi 0, gotowe etykiety ludzkie ograniczone do komponentu, który sprawdzają.
- Licencje zbiorów nazwane, tekst zbiorów nieredistrybuowany, materiał osób trzecich wyłączony. NeurIPS 12 w treści.
- Dyscyplina wersji: hashe manifestu, cytowanie dokładnej wersji, brak twierdzenia PASS dla bieżących hashów, zgoda odróżniona od PASS.
- Ujawnienie AI wyraźne i powtarzane, z nazwanym ryzykiem zgubienia w eksporcie. Jakość ujawnienia nie jest problemem, podpis jest.

## Kolejność napraw

1. Paulina decyduje drogę 1 albo 2. Reszta od tego zależy.
2. Suplement z kodem i danymi jako osobny rekord z DOI wersji.
3. Nazwane deklaracje: konflikt interesów, finansowanie, wkład, afiliacja, korespondencja, ORCID, etyka i badania z ludźmi, szerszy wpływ, dostępność danych i kodu.
4. Wypełnione checklisty NeurIPS i ARR, oświadczenia ICLR.
5. Krótki artykuł EN 8 do 9 stron plus apendyks.
6. Depozyt Zenodo dokładnych bajtów z DOI wydrukowanym w środku.
7. arXiv dopiero po drodze 2, z endorsementem i sprawdzoną licencją. Moderacja arXiv to nie recenzja, a identyfikator arXiv nigdy nie znaczy przyjęcia.
