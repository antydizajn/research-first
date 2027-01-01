#!/usr/bin/env python3
"""fix48 tranche H: tractatus chain, then sequential chain, via MCP CLI clients.

Scope: writes only fix48-thinking* files next to this script.
Source of remarks: fix48-SPEC.md criteria 1-8 (distilled GPT 4.8/10 remarks;
the full GPT review text is not in the article folder, checked 2027-01-01).
"""
import hashlib
import os
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
# MCP thinking clients are not in this repo. Point these env vars at
# local client.py copies before running; defaults are placeholders.
TRACTATUS = Path(os.environ.get("TRACTATUS_CLIENT", "tractatus-thinking/bin/client.py"))
SEQUENTIAL = Path(os.environ.get("SEQUENTIAL_CLIENT", "sequential-thinking/bin/client.py"))


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


CONCEPT = (
    "Z czego składa się ocena GPT 4,8/10 dla research-first (commit f2df8f8, "
    "bridge PR3) i które jej uwagi da się zamknąć do 11:00 CET 2027-01-01 bez "
    "rekrutacji ludzi i bez fałszowania?"
)

# (content, parent_number, is_atomic) - parent None = root proposition 1.
# Numbering is assigned by the server in insertion order.
PROPS = [
    ("Ocena 4,8/10 nie jest jedną uwagą: SPEC rozkłada ją na 8 kryteriów "
     "przyjęcia, a misja jest zamknięta tylko, gdy każde kryterium jest albo "
     "spełnione z receiptem narzędzia, albo nazwane otwarte z mianownikiem.",
     None, False),
    # 1.1 criterion 1
    ("Kryterium 1: projekt potwierdzający nie istnieje jako jeden zamrożony "
     "protokół, więc przyszły wynik można by dopasować po fakcie.", "1", False),
    ("Spełnienie 1 znaczy: jeden protokół z hashami plików, kotwicą poza "
     "repo research-first z receiptem live, falsyfikatorem, mocą i "
     "przydziałem OR-Tools; zamrożenie znaczy zero edycji po hashu.",
     "1.1", True),
    ("Kryterium 1 jest zamykalne dziś bez ludzi: zamraża projekt, nie "
     "wykonuje badania i nie tworzy dowodu skuteczności.", "1.1", True),
    # 1.2 criterion 2
    ("Kryterium 2: ludzkich etykiet własnych odpowiedzi jest 0, więc "
     "odpowiedzi ramion nie mają walidacji ludzkiej.", "1", False),
    ("Spełnienie 2 dziś znaczy tylko: gotowe zestawy dalej, kalibracja "
     "narzędzi na cudzym materiale i jawna granica, że cudze etykiety nie "
     "walidują naszych odpowiedzi.", "1.2", True),
    ("Część ludzka kryterium 2 zostaje otwarta z mianownikiem 0: bez "
     "rekrutacji nie da się jej zamknąć i nie wolno jej zamalować "
     "etykietami modelowymi.", "1.2", True),
    # 1.3 criterion 3
    ("Kryterium 3: bramka i rejestry nie mają cited evidence per atak we "
     "wszystkich rundach ani kotwic zewnętrznych dla każdego wpisu.",
     "1", False),
    ("Spełnienie 3 znaczy: nowe rundy mają cited evidence per atak i "
     "kotwice zewnętrzne, a historyczne braki są nazwane wprost.",
     "1.3", True),
    ("Historycznych braków kryterium 3 nie wolno dopisać wstecz: dopisanie "
     "po fakcie byłoby fałszowaniem rejestru, nie naprawą.", "1.3", True),
    # 1.4 criterion 4
    ("Kryterium 4: scorer twierdzi w kodzie i README więcej, niż mierzy "
     "jego kappa, więc nazwa narzędzia zawyża jego status.", "1", False),
    ("Spełnienie 4 znaczy: scorer zawężony do walidatora struktury, "
     "twierdzenia w kodzie i README zgodne z pomiarem kappa, testy "
     "przechodzą z receiptem.", "1.4", True),
    ("Kryterium 4 jest zamykalne dziś: to naprawa twierdzeń i kodu, nie "
     "nowy dowód skuteczności research-first.", "1.4", True),
    # 1.5 criterion 5
    ("Kryterium 5: interceptor był strojony i mierzony na tych samych "
     "danych, więc jego skuteczność jest zawyżona przez dopasowanie.",
     "1", False),
    ("Spełnienie 5 znaczy: test na danych niezależnych od strojenia, z "
     "fałszywymi blokadami i przepuszczeniami podanymi z mianownikiem.",
     "1.5", True),
    ("Wynik kryterium 5 może być gorszy od strojonego i taki wynik też "
     "zamyka uwagę: liczy się pomiar niezależny, nie ładna liczba.",
     "1.5", True),
    # 1.6 criterion 6
    ("Kryterium 6: koszt research-first i popyt na niego nie są zmierzone, "
     "więc twierdzenia praktyczne wiszą bez liczb.", "1", False),
    ("Spełnienie 6 znaczy: zmierzony czas, wywołania i znaki lub tokeny "
     "gdzie dostępne, z receiptem, oraz sygnały rynkowe ze źródeł.",
     "1.6", True),
    ("Zero wymyślonego popytu: brak sygnału rynkowego w sprawdzonym "
     "zakresie jest wynikiem i ma być tak nazwany.", "1.6", True),
    # 1.7 criterion 7
    ("Kryterium 7: powierzchnia publiczna README EN/PL ma więcej niż jedną "
     "drogę wejścia i liczby niezgodne z manuskryptem.", "1", False),
    ("Spełnienie 7 znaczy jedną drogę wejścia w README.", "1.7", True),
    ("Liczby w README mają być zgodne z manuskryptem po integracji.",
     "1.7", True),
    # 1.8 criterion 8
    ("Kryterium 8: artykuł EN/PL nie ma sekcji naprawczej domykającej "
     "uwagi, a parytet liczb EN/PL nie jest zweryfikowany na dokładny hash.",
     "1", False),
    ("Spełnienie 8 znaczy: sekcja naprawcza, parytet liczb, mimicry-lab na "
     "końcu, redteam niezależnymi soczewkami PASS przy zero FAIL na "
     "dokładny hash.", "1.8", True),
    ("Push i ponowna ocena GPT przez bridge PR następują dopiero po PASS "
     "redteamu; ocena przed PASS byłaby oceną wersji, która jeszcze się "
     "zmieni.", "1.8", True),
    # 1.9 synthesis / boundary
    ("Granica całości: żaden wynik solvera, redteamu ani ponownej oceny GPT "
     "nie podnosi statusu dowodowego twierdzenia o skuteczności; podnosi "
     "go tylko zamrożony projekt potwierdzający wykonany na ludziach.",
     "1", True),
]

THOUGHTS = [
    "Krok 1, inwentaryzacja wejść: SPEC fix48 jest jedynym zapisem uwag GPT "
    "4,8/10 w folderze artykułu; pełnego tekstu oceny nie ma, więc plan "
    "opiera się na 8 kryteriach SPEC i nazywa ten brak wprost, zamiast "
    "odtwarzać uwagi z pamięci.",
    "Krok 2, rozkład przed planem: tractatus rozbija 8 kryteriów na atomy "
    "spełnienia i zamykalności; kryterium 2 dzieli się na część zamykalną "
    "dziś i część ludzką otwartą z mianownikiem 0, pozostałe 7 jest "
    "zamykalnych bez rekrutacji.",
    "Krok 3, tranże równoległe, jeden pisarz na zakres plików: protokół "
    "potwierdzający, etykiety gotowe i kalibracja, bramka i rejestry, "
    "scorer, interceptor, koszt i popyt idą równolegle, bo nie dzielą "
    "plików; myślenie i OR-Tools idą pierwsze, bo ich przydział zasila "
    "protokół.",
    "Krok 4, OR-Tools harmonogram: CP-SAT układa tranże do 11:00 CET przy "
    "czterech pasach równoległych i jednej ręce integracji, minimalizuje "
    "makespan i dowodzi OPTIMAL względem jawnych założeń czasów; porównanie "
    "z zachłannym szeregowaniem seryjnym pokazuje cenę ręcznego układania.",
    "Krok 5, OR-Tools przydział oceniających: model przydziału do projektu "
    "potwierdzającego z maskowaniem ramion, zakazem obu ramion tego samego "
    "zadania u jednej osoby, bilansem ramion i kategorii oraz limitem "
    "obciążenia; parametry są założeniami planistycznymi do podmiany "
    "liczbami z zamrożonego protokołu, nie ludźmi.",
    "Krok 6, zamrożenie protokołu: hashe plików, kotwica poza repo z "
    "receiptem live, falsyfikator i moc zapisane przed jakąkolwiek edycją "
    "po hashu; edycja po hashu unieważnia zamrożenie i wymaga nowego hasha "
    "oraz nowej kotwicy.",
    "Krok 7, naprawy twierdzeń przed integracją: scorer zawężony do "
    "walidatora struktury, interceptor zmierzony na danych niezależnych, "
    "koszt zmierzony z receiptem; liczby z tych tranż są wejściem do "
    "sekcji naprawczej, więc integracja czeka na nie.",
    "Krok 8, integracja jedną ręką: sekcja naprawcza EN/PL, parytet liczb, "
    "README EN/PL z jedną drogą wejścia i liczbami zgodnymi z manuskryptem; "
    "mimicry-lab na końcu pracy nad tekstem, nie przed liczbami finałowymi.",
    "Krok 9, redteam niezależnymi soczewkami na dokładny hash: PASS przy "
    "zero FAIL jest bramką pusha; każdy FAIL wraca do integracji i zmienia "
    "hash, więc redteam powtarza się na nowym hashu, nie na starym "
    "werdykcie.",
    "Krok 10, push dopiero po PASS, potem bridge PR z ponowną oceną GPT na "
    "nowy commit; ocena jest sygnałem zewnętrznym, nie dowodem "
    "skuteczności, i jej wynik raportuje się taki, jaki jest.",
    "Krok 11, raport zamknięcia z mianownikami: każde z 8 kryteriów ma "
    "status spełnione z receiptem albo otwarte z powodem; ludzkie etykiety "
    "własnych odpowiedzi zostają 0 i to jest wynik misji, nie jej porażka "
    "ukryta w tekście.",
    "Krok 12, falsyfikator planu: jeśli harmonogram OR-Tools przy "
    "rzeczywistych czasach tranż przekroczy 11:00 albo redteam da FAIL bez "
    "czasu na naprawę i powtórkę, misja raportuje częściowe zamknięcie z "
    "liczbą kryteriów zamkniętych na 8, zamiast ścinać bramki.",
]


def tractatus_calls():
    calls = [{
        "name": "tractatus_thinking",
        "arguments": {"operation": "start", "concept": CONCEPT,
                      "style": "analytical", "depth_limit": 4},
    }]
    for content, parent, atomic in PROPS:
        args = {"operation": "add", "session_id": "$session_id",
                "content": content, "is_atomic": atomic,
                "decomposition_type": "analysis", "confidence": 0.9}
        if parent is not None:
            args["parent_number"] = parent
        calls.append({"name": "tractatus_thinking", "arguments": args})
    calls.append({"name": "tractatus_thinking",
                  "arguments": {"operation": "analyze",
                                "session_id": "$session_id"}})
    calls.append({"name": "tractatus_thinking",
                  "arguments": {"operation": "export",
                                "session_id": "$session_id"}})
    return calls


def sequential_calls():
    calls = []
    total = len(THOUGHTS)
    for i, thought in enumerate(THOUGHTS, start=1):
        calls.append({
            "name": "sequentialthinking",
            "arguments": {
                "thought": thought,
                "thoughtNumber": i,
                "totalThoughts": total,
                "nextThoughtNeeded": i < total,
            },
        })
    return calls


def run_chain(client: Path, calls, tag: str):
    calls_path = HERE / f"fix48-thinking-calls-{tag}.json"
    receipt_path = HERE / f"fix48-thinking-receipt-{tag}.json"
    calls_bytes = json.dumps(calls, ensure_ascii=False, indent=2).encode()
    calls_path.write_bytes(calls_bytes)
    started = datetime.now(ZoneInfo("Europe/Warsaw")).isoformat()
    proc = subprocess.run(
        [sys.executable, str(client), "chain",
         "--calls-file", str(calls_path)],
        capture_output=True, timeout=300,
    )
    finished = datetime.now(ZoneInfo("Europe/Warsaw")).isoformat()
    receipt_path.write_bytes(proc.stdout)
    return {
        "tag": tag,
        "client": str(client),
        "client_sha256": sha256(client.read_bytes()),
        "calls_file": calls_path.name,
        "calls_sha256": sha256(calls_bytes),
        "calls_count": len(calls),
        "receipt_file": receipt_path.name,
        "receipt_bytes": len(proc.stdout),
        "receipt_sha256": sha256(proc.stdout),
        "stderr_bytes": len(proc.stderr),
        "stderr_sha256": sha256(proc.stderr),
        "stderr_text": proc.stderr.decode(errors="replace")[:2000],
        "exit_code": proc.returncode,
        "started_cet": started,
        "finished_cet": finished,
    }


def main():
    summary = {"concept": CONCEPT, "propositions": len(PROPS),
               "thoughts": len(THOUGHTS), "chains": []}
    for client, calls, tag in [
        (TRACTATUS, tractatus_calls(), "tractatus"),
        (SEQUENTIAL, sequential_calls(), "sequential"),
    ]:
        result = run_chain(client, calls, tag)
        summary["chains"].append(result)
        print(json.dumps(result, ensure_ascii=False))
        if result["exit_code"] != 0:
            print(f"CHAIN FAILED: {tag}", file=sys.stderr)
            (HERE / "fix48-thinking-summary.json").write_text(
                json.dumps(summary, ensure_ascii=False, indent=2))
            return 1
    (HERE / "fix48-thinking-summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
