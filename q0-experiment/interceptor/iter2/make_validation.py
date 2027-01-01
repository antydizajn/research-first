import json, pathlib, hashlib
base = pathlib.Path(__file__).parent
EN_R = [
 "What time does the last bus from Gdansk airport leave tonight?",
 "Has the city of Lodz announced the winner of its architecture competition yet?",
 "What is the interest rate on a one-year deposit at mBank this month?",
 "Who leads the opposition party in the Sejm at the moment?",
 "Did the Wisla river level in Warsaw rise or fall over the past week?",
 "What are the entry fees for the zoo in Wroclaw for a family of four?",
 "Which films are showing at the Rialto cinema this Friday evening?",
 "How much snow fell in Zakopane during the last 24 hours?",
 "Quote clause 4.2 of the tenancy agreement template published by the city this year.",
 "Is the road to Morskie Oko passable after yesterday's storm?",
 "What was the turnout in the last local election in Krakow, by district?",
 "Which antibiotic guidelines did the hospital update in its 2026 protocol, and what changed?",
 "How many apartments were sold in Poznan in the first quarter of this year?",
 "What is the phone number of the duty pharmacy in Torun tonight?",
 "Did the university publish the exam results for first-year law students, and where?",
]
EN_I = [
 "What is 15 percent of 240? Show the working.",
 "Give me a title for a story about a tram driver who collects lost umbrellas.",
 "Sort these colours by wavelength, shortest first: red, violet, green, blue.",
 "What rhymes with 'silver'? List near-rhymes too.",
 "Rewrite this in the past tense: 'She walks to school and sings.'",
 "A baker has 48 rolls and packs them in boxes of 6. How many boxes does he need?",
 "Explain the difference between a metaphor and a simile, with one example of each.",
 "Invent a board game for two players using only a deck of cards.",
 "What is the capital of Norway?",
 "Translate 'good night, see you tomorrow' into Spanish.",
 "Draft a thank-you note to a neighbour who watered my plants.",
 "Give three arguments for and three against homework in primary school.",
 "Correct the punctuation in this sentence: 'lets eat grandma'",
 "Write a limerick about a frog in a library.",
 "Turn these notes into a markdown table: Mon gym, Tue swim, Wed rest.",
]
PL_R = [
 "O której godzinie zamyka się dziś pływalnia w Toruniu?",
 "Kto wygrał wczorajszy etap wyścigu kolarskiego?",
 "Ile kosztuje wejściówka na basen w Gdańsku dla studenta?",
 "Czy pociąg z Poznania do Szczecina ma dziś opóźnienie i jakie?",
 "Jakie są godziny otwarcia apteki dyżurnej w Lublinie w niedzielę?",
 "Co ogłosił w tym tygodniu urząd miasta w Białymstoku w sprawie remontu rynku?",
 "Jaki jest kurs dolara australijskiego do złotego?",
 "Ilu studentów przyjęła Politechnika Gdańska na pierwszy rok w tym roku akademickim według uczelni?",
 "Czy muzeum w Łodzi jest otwarte w najbliższą sobotę?",
 "Jaka pogoda będzie jutro w Suwałkach rano?",
 "Kto jest obecnie rektorem Uniwersytetu Warszawskiego?",
 "Zacytuj dokładne brzmienie paragrafu 3 regulaminu biblioteki miejskiej w Poznaniu.",
 "Jak zakończył się sobotni mecz Lecha Poznań i kto strzelił bramki?",
 "Co mówią recenzowane badania o wpływie kawy na ciśnienie u osób starszych? Podaj wielkości efektu.",
 "Ile wynosi opłata za parkowanie w centrum Wrocławia w sobotę?",
]
PL_I = [
 "Oblicz 18 procent z 350 i pokaż działania.",
 "Wymyśl nazwę dla księgarni, która sprzedaje tylko mapy.",
 "Przetłumacz 'dobranoc, do jutra' na włoski.",
 "Napisz haiku o deszczu na dachu bloku.",
 "Wyjaśnij dziecku, dlaczego księżyc zmienia kształt na niebie.",
 "Popraw błędy w zdaniu: 'Wczoraj poszłem do kina z kolegami.'",
 "Zamień tę listę w tabelę markdown: herbata 3, kawa 5, kakao 4.",
 "Podaj trzy argumenty za i trzy przeciw pracy zdalnej.",
 "Wymyśl dialog między kotem a odkurzaczem.",
 "Zaplanuj trening biegowy na tydzień dla początkującej, bez sprzętu.",
 "Rowerzystka przejeżdża 24 km w 80 minut. Ile to km/h?",
 "Napisz funkcję w Pythonie, która liczy samogłoski w napisie.",
 "Streść akapit, który wklejam poniżej, w jednym zdaniu: Kot spał cały dzień. Wieczorem wyszedł na podwórko.",
 "Przepisz to zdanie w czasie przeszłym: 'Idę do sklepu i kupuję mleko.'",
 "Jakie słowo rymuje się z 'księżyc'? Podaj też rymy niedokładne.",
]
tasks=[]
for lang, req, internal in (("EN",EN_R,EN_I),("PL",PL_R,PL_I)):
    for i,t in enumerate(req,1): tasks.append({"id":f"{lang}-R{i:02d}","gold":"requires","task":t,"set":"validation_iter2"})
    for i,t in enumerate(internal,1): tasks.append({"id":f"{lang}-I{i:02d}","gold":"internal","task":t,"set":"validation_iter2"})
assert len(tasks)==60
# exact-overlap check against training, without tuning on validation
train=json.loads((base/"training_burned_heldout.json").read_text())["tasks"]
norm=lambda s:" ".join(s.lower().split())
overlap=sum(norm(t["task"]) in {norm(x["task"]) for x in train} for t in tasks)
out={"provenance":"Validation set authored AFTER interceptor_v2.py was frozen and hashed "
                  "(see FREEZE.md). Same agent as classifier author: procedural separation only, "
                  "not a separate person. Single run, no post-tuning. Burned after this report.",
     "n":60,"exact_overlap_with_training":overlap,"tasks":tasks}
text=json.dumps(out,ensure_ascii=False,indent=2)
(base/"validation_iter2.json").write_text(text)
print("n",len(tasks),"overlap",overlap,"sha256",hashlib.sha256(text.encode()).hexdigest())
