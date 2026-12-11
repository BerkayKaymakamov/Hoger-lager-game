"""Uitvoercontroles voor les 2–7, met testinvoer en vervolgstappen."""

import re
from dataclasses import dataclass


@dataclass
class Case:
    label: str
    matches: object
    answers: tuple = ()
    edits: tuple = ()
    probe: str = ""
    response_group: str = ""


@dataclass
class Control:
    file: str
    title: str
    hint: str
    reflection: str
    cases: tuple


def control(file, title, hint, reflection, *cases):
    return Control(file + ".py", title, hint, reflection, cases)


def has(*words):
    return lambda lines, _: all(word.casefold() in "\n".join(lines).casefold() for word in words)


def ends(*values):
    return lambda _, nums: nums[-len(values):] == list(values)


def phrase(text, present):
    return lambda lines, _: has(text)(lines, []) == present


def last_lines(*expected):
    return lambda lines, _: [line.casefold() for line in lines[-len(expected):]] == [
        line.casefold() for line in expected
    ]


def sequence(*values):
    return lambda _, nums: any(nums[i:i + len(values)] == list(values)
                              for i in range(len(nums)))


def input_cases(*rows):
    return tuple(Case(label, match, tuple(answers)) for label, match, answers in rows)


def varied(name, *rows):
    return tuple(Case(label, match, edits=((name, value),)) for label, match, value in rows)


def different_responses(*inputs, group=""):
    return tuple(Case(f"Invoer {values!r}", lambda lines, _: bool(lines), values, response_group=group)
                 for values in inputs)


def stars(lines, _):
    widths = [len(line) for line in lines if set(line) == {"*"}]
    return any(widths == list(range(1, h + 1)) + list(range(h, 0, -1))
               + list(range(1, 2 * h, 2)) for h in (5, 8))


START_STORY = {
    "Je staat voor een kasteel.",
    "De poort gaat open.",
    "Je stapt naar binnen.",
}


def contains_sequence(values, expected):
    remaining = iter(values)
    return all(value in remaining for value in expected)


LESSONS = {
    1: (
        [
            control('opdracht-01', 'Startprogramma',
                    'Neem de eerste print-regel uit het werkboek over en run het bestand.',
                    'Leg in gewone taal uit wat jouw print-regel toont.',
                    Case('Toon minstens één regel',
                         lambda lines, _: bool(lines))),
            control('opdracht-02', 'Eigen verhaal',
                    'Bekijk het aantal regels in de terminal. Gebruik de drie print-regels voor drie gebeurtenissen uit je eigen verhaal.',
                    'Verwissel twee print-regels in gedachten en voorspel hoe het verhaal dan klinkt.',
                    Case('Toon drie regels met je eigen verhaal',
                         lambda lines, _: len(lines) == 3 and set(lines) != START_STORY)),
            control('opdracht-03', 'Waarden volgen',
                    'Volg de waarde van levens vanaf de eerste regel en kijk welke waarde bij elke print-regel hoort.',
                    'Wijs aan welke regel levens verandert en leg uit waarom de tweede print-regel 2 toont.',
                    Case('Toon eerst 3 en daarna 2',
                         lambda _, numbers: numbers == [3, 2])),
            control('opdracht-fouten', 'Twee fouten opsporen',
                    'Zoek de print-regel die het aantal levens moet tonen. Welke waarde krijgt levens eerder in het bestand?',
                    'Leg uit waarom je eerst het open haakje zag en pas daarna de onbekende naam.',
                    Case('Toon de 3 resterende levens',
                         lambda _, numbers: numbers == [3])),
            control('opdracht-04', 'Spelersprofiel',
                    'Zoek waar de speler tien punten krijgt. Volg vanaf daar de score en de levens tot de eindstand.',
                    'Wijs aan waar de score stijgt en waar de speler een leven verliest.',
                    Case('Toon als eindstand 2 levens en 30 punten',
                         lambda _, numbers: numbers[-2:] in ([2, 30], [30, 2]))),
        ],
        [
            control('verdieping-01', 'Avontuur',
                    'Begin met de naam, levens en score. Toon de beginstand en volg daarna per gebeurtenis welke waarde verandert.',
                    'Voorspel wat er met de eindstand gebeurt als je met 8 levens begint. Probeer het daarna.',
                    Case('Toon de beginstand en eindstand (5 of 8 levens, 0 punten aan het begin)',
                         lambda _, n: any((contains_sequence(n, [start, 0, start - lost, score]) for start in (5, 8) for lost, score in ((1, 10), (2, 30), (2, 60)))))),
            control('verdieping-01', 'Avontuur uitbreiden',
                    'Volg vanaf de eerste schat wat de tweede schat en de volgende val met de eindstand doen.',
                    'Verander de waarde van de tweede schat en voorspel de nieuwe score voordat je runt.',
                    Case('Toon 2 verloren levens en een eindscore van 30 of 60',
                         lambda _, n: any((contains_sequence(n, [start, 0]) and n[-2:] == [start - 2, score] for start in (5, 8) for score in (30, 60))))),
            control('verdieping-02', 'Twee spelers, één ruil',
                    'Bekijk de scores vlak vóór en vlak na de ruil. Controleer of beide oude waarden nog beschikbaar zijn.',
                    'Probeer twee gelijke beginscores en voorspel welke score na de beloning verandert.',
                    Case('Toon beide scores vóór en na de ruil en na de beloning van 5 punten',
                         lambda _, n: len(n) == 6 and n[2:] == [n[1], n[0], n[1] + 5, n[0]])),
        ],
    ),
    2: (
        [
            control("opdracht-02", "Optellen en samenvoegen",
                    "Kijk welke waarden tussen aanhalingstekens staan.",
                    "Leg uit waarom dezelfde cijfers twee verschillende uitkomsten geven.",
                    Case("8 en 2 leveren 10 en 82", sequence(10, 82))),
            control("opdracht-03", "Begroeting voor speler en team",
                    "Controleer welke waarde elke input-regel bewaart en welke waarden je toont.",
                    "Verander beide antwoorden en voorspel welke delen van de begroeting veranderen.",
                    *input_cases(
                        ("Nova en Blauw verschijnen", has("Nova", "Blauw"), ("Nova", "Blauw", "Nova", "Blauw")),
                        ("Sam en Groen verschijnen", has("Sam", "Groen"), ("Sam", "Groen", "Sam", "Groen")))),
            control("opdracht-04", "Munten verdelen en speeltijd berekenen",
                    "Bereken eerst het nieuwe totaal. Kijk daarna wat gehele deling en rest opleveren.",
                    "Waarvoor heb je int nodig en waarom mag speeltijd een kommagetal zijn?",
                    *input_cases(
                        ("0 munten → 1 groep, 0 over", sequence(1, 0), ("14", "0", "Nova", "4")),
                        ("12 munten → 3 groepen, 2 over", sequence(3, 2), ("14", "12", "Sam", "4")),
                        ("4 levels → 10 minuten", ends(10), ("14", "12", "Sam", "4")))),
        ],
        [
            control("verdieping-01", "Zoekcode voor gevonden voorwerpen",
                    "Volg beide antwoorden vanaf input. Welke tekens gaan verloren als je het nummer naar int omzet?",
                    "Leg uit waarom 007 als tekst bewaard blijft.",
                    *input_cases(
                        ("B2 en 007 → B2-007", has("B2-007"), ("B2", "007")),
                        ("A1 en 42 → A1-42", has("A1-42"), ("A1", "42")))),
            control("verdieping-02", "Speeltijd, teams en kosten",
                    "Volg de berekening per onderdeel. Reken de speelduur en kosten ook met de hand na.",
                    "Welke tussenwaarde gebruik je opnieuw om de kosten per speler te berekenen?",
                    *input_cases(
                        ("4 rondes van 2.5 → 10 minuten en 17 spelers → 3 teams, 2 over",
                         lambda lines, nums: 10 in nums and sequence(3, 2)(lines, nums),
                         ("4", "2.5", "17", "5", "40", "2.50")),
                        ("3 rondes van 1.5 → 4.5 minuten", has("4.5"), ("3", "1.5", "17", "5", "40", "2.50")),
                        ("10 spelers → 6.50 per speler", has("6.5"), ("4", "2.5", "10", "5", "40", "2.50")))),
        ],
    ),
    3: (
        [
            control("opdracht-02", "Bonusgrens en Game over",
                    "Kijk goed naar het verschil tussen op de grens en net onder de grens.",
                    "Lees de voorwaarden hardop en leg uit waar je gelijkheid toestaat.",
                    *varied("score", ("19 → geen bonus", phrase("Bonus!", False), 19),
                            ("20 → bonus", has("Bonus!"), 20), ("21 → bonus", has("Bonus!"), 21)),
                    *varied("levens", ("1 leven → geen Game over", phrase("Game over", False), 1),
                            ("0 levens → Game over", has("Game over"), 0),
                            ("−1 leven → Game over", has("Game over"), -1))),
            control("opdracht-03", "Toegang op leeftijd",
                    "Vergelijk wat je programma bij 11 en 12 toont. Volg de if en de else.",
                    "Leg uit waarom 12 en 13 in dezelfde route terechtkomen.",
                    *different_responses(("Parijs", "11"), ("Parijs", "12"), ("Parijs", "13"), group="toegang")),
            control("opdracht-04", "Medaillegrenzen en routemenu",
                    "Loop de voorwaarden van boven naar beneden af en bekijk welke als eerste waar is.",
                    "Waarom komt de hoogste medaillegrens bovenaan?",
                    *(Case(f"{score} punten → {medal}", has(medal), ("links",), (("score", score),))
                      for score, medal in ((14, "Brons"), (15, "Zilver"), (29, "Zilver"), (30, "Goud"))),
                    *different_responses(("links",), ("rechts",), ("rechtdoor",), ("onbekend",), group="menu")),
        ],
        [
            control("verdieping-01", "Welkom en Game over",
                    "Controleer de keuze op leeftijd los van de voorwaarde voor levens.",
                    "Waarom moet Game over een aparte controle zijn?",
                    *(Case(f"{age} jaar, {lives} levens", lambda lines, _, n=lives: bool(lines) and has("Game over")(lines, []) == (n <= 0),
                            ("Nova", str(age)), (("levens", lives),))
                      for age, lives in ((11, 1), (12, 0), (13, -1)))),
            control("verdieping-02", "Ticketprijzen",
                    "Controleer welk tarief je kiest en vermenigvuldig dat met de groepsgrootte.",
                    "Waarom controleer je de grens van 20 vóór de grens van 10?",
                    *(Case(f"{size} personen → {total} euro", ends(total), (str(size),))
                      for size, total in ((9, 90), (10, 80), (19, 152), (20, 120)))),
            control("verdieping-03", "Winkel en saldo",
                    "Volg de waarde van het saldo. Kijk bij welke route er munten van afgaan.",
                    "Leg uit hoe je voorkomt dat een onbekend product munten kost.",
                    *(Case(f"{coins} munten, {item} → {left} over", ends(left), (str(coins), item))
                      for coins, item, left in ((4, "drankje", 4), (5, "drankje", 0),
                                                (12, "zwaard", 0), (20, "zwaard", 8), (20, "boek", 20)))),
        ],
    ),
    4: (
        [
            control("opdracht-02", "Levels en eindmelding",
                    "Kijk welke waarden range oplevert en op welke inspringing Klaar staat.",
                    "Waarom verschijnt Klaar precies één keer?",
                    Case("Level 1 t/m 4, daarna één keer Klaar",
                         lambda lines, _: last_lines("Level 1", "Level 2", "Level 3", "Level 4", "Klaar")(lines, [])
                         and sum(line.casefold() == "klaar" for line in lines) == 1)),
            control("opdracht-03", "Aftellen met range",
                    "Schrijf start, stop en stap op. De stopwaarde telt niet mee.",
                    "Waarom heeft aftellen een negatieve stap nodig?",
                    Case("12, 9, 6, 3", sequence(12, 9, 6, 3))),
            control("opdracht-04", "Laatste ronde en puntentotaal",
                    "Controleer welke regels bij elke ronde horen en welke pas daarna moeten draaien.",
                    "Waarom begint het totaal vóór de loop op nul?",
                    Case("Vijf rondes → één slotmelding en 150 punten",
                         lambda lines, nums: sum(line.casefold() == "laatste ronde!" for line in lines) == 1
                         and ends(150)(lines, nums))),
        ],
        [
            control("verdieping-01", "Aftelling en rondes",
                    "Kijk waar de tweede loop begint en welke regels bij de eerste loop horen.",
                    "Leg uit waarom Start! tussen de twee loops staat.",
                    Case("Aftellen, Start!, daarna ronde 1 t/m 5",
                         last_lines("12", "9", "6", "3", "Start!", *(f"Ronde {n}" for n in range(1, 6))))),
            control("verdieping-02", "Pauzes in het toernooi",
                    "Kijk bij welke rondenummers de rest bij delen door drie nul is.",
                    "Voorspel bij negen rondes waar de extra pauze verschijnt.",
                    Case("Pauze na elk veelvoud van 3",
                         lambda lines, nums: bool(nums) and nums == list(range(1, int(nums[-1]) + 1))
                         and [lines[i - 1] for i, line in enumerate(lines) if i and line.casefold() == "pauze"]
                         == [line for line in lines if (match := re.search(r"\d+", line))
                             and int(match[0]) % 3 == 0]
                         and nums[-1] in (8, 9))),
            control("verdieping-03", "Driehoeken en piramide",
                    "Tel eerst de sterren per regel en bekijk daarna de spaties vóór de sterren.",
                    "Voorspel wat er verandert als je de hoogte op 8 zet.",
                    Case("Drie vormen bij hoogte 5 of 8", stars)),
        ],
    ),
    5: (
        [
            control("opdracht-02", "Energiemeter",
                    "Volg de energie één ronde tegelijk. Kijk wanneer de voorwaarde onwaar wordt.",
                    "Wat verschijnt er als de energie op nul begint?",
                    Case("Energie verandert van 6 naar 4 en 2", sequence(6, 4, 2))),
            control("opdracht-03", "Geldige keuzes en break",
                    "Controleer of elk ongeldig antwoord binnen de loop opnieuw om invoer vraagt.",
                    "Wijs aan welke regel de tweede versie uit de loop laat stappen.",
                    *different_responses(("bos", "start", "start"), ("banaan", "kasteel", "fout", "stop", "fout", "stop"))),
            control("opdracht-04", "Pogingen tellen",
                    "Tel ook het eerste antwoord mee. Volg apart de teller van de toegangscode en die van het raadspel.",
                    "Waarom telt het juiste antwoord ook als poging?",
                    *input_cases(
                        ("Meteen goed bij beide → 1 en 1", sequence(1, 1), ("python", "7")),
                        ("1 fout bij het raadspel → 1 en 2", sequence(1, 2), ("python", "4", "7")),
                        ("2 fouten bij beide → 3 en 3", sequence(3, 3), ("hallo", "geheim", "python", "4", "9", "7")))),
        ],
        [
            control("verdieping-02", "De laadpaal",
                    "Kijk eerst wanneer de invoerloop stopt en daarna welke actie bij de keuze hoort.",
                    "Waarom toont stop geen laadstanden?",
                    *input_cases(
                        ("Ongeldig, dan start → 2, 4, 6", sequence(2, 4, 6), ("banaan", "start")),
                        ("Stop → melding zonder laadstanden",
                         lambda lines, nums: bool(lines) and not any(n in nums for n in (2, 4, 6)), ("stop",)))),
            control("verdieping-03", "Quiz met herkansingen",
                    "Volg de teller vanaf het eerste antwoord en kijk waar je de limiet controleert.",
                    "Probeer met je eigen juiste antwoord meteen goed, op poging drie goed en drie keer fout."),
        ],
    ),
    6: (
        [
            control("opdracht-02", "Wapens en locaties opvragen",
                    "Tel de posities vanaf nul. Kijk welke index bij het eerste en laatste gebied hoort.",
                    "Waarom heeft Kasteel index 3?",
                    Case("Boog, Bos en Kasteel", last_lines("boog", "Bos", "Kasteel"))),
            control("opdracht-03", "Sleutel gebruiken",
                    "Vergelijk de inventaris vóór en na het gebruik. Controleer of de sleutel aanwezig is voordat je hem verwijdert.",
                    "Wat moet je programma doen als er alleen een kaart in de lijst staat?",
                    Case("De kaart blijft over", has("kaart")),
                    Case("Laatste inventarisregel bevat geen sleutel",
                         lambda lines, _: bool(lines) and "kaart" in lines[-1].casefold() and "sleutel" not in lines[-1].casefold())),
            control("opdracht-04", "Willekeurige vondst",
                    "Gebruik een lege inventaris en kijk hoeveel keer je een vondst toevoegt.",
                    "Welke drie mogelijke uitkomsten kan je programma tonen?",
                    Case("Inventaris toont precies één mogelijke vondst",
                         lambda lines, _: bool(lines) and len(re.findall(r"\b(?:kaart|sleutel|drankje)\b", lines[-1].casefold())) == 1)),
            control("opdracht-05", "Drie aanvallen",
                    "Kijk of zowel het kiezen van de aanval als het kiezen van schade binnen de loop staat.",
                    "Test de zware-aanvalsmelding met vaste schade 6, 7 en 8.",
                    Case("Drie schadewaarden tussen 2 en 8",
                         lambda _, nums: len(nums) == 3 and all(2 <= damage <= 8 for damage in nums))),
        ],
        [
            control("verdieping-01", "Steen, papier, schaar",
                    "Volg welke keuze bij welke speler hoort. Controleer ongeldige invoer vóór je een winnaar bepaalt.",
                    "Hoe zorg je dat één ronde precies één uitslag heeft?",
                    *input_cases(
                        ("Steen, schaar → speler 1 wint", has("speler 1", "wint"), ("steen", "schaar")),
                        ("Steen, papier → speler 2 wint", has("speler 2", "wint"), ("steen", "papier")),
                        ("Twee gelijke keuzes → gelijkspel", has("gelijkspel"), ("steen", "steen")),
                        ("Onbekende keuze → foutmelding", has("ongeldige keuze"), ("water", "steen")))),
            control("verdieping-02", "Loting met punten",
                    "Vergelijk de drie bedragen met het totaal en controleer de lijst met winnaars.",
                    "Welke waarden kunnen per run verschillen en welke aantallen blijven gelijk?"),
            control("verdieping-03", "Hoe vaak wint Noor?",
                    "Tel hoe vaak Noor in de getoonde lijst staat en vergelijk met de teller.",
                    "Voorspel de teller als elke trekking Noor oplevert.",
                    Case("Tien namen en een bijpassende teller",
                         lambda lines, nums: bool(nums) and any(
                             len(names) == 10 and names.count("noor") == nums[-1]
                             for line in lines
                             for names in [re.findall(r"\b(?:noor|sam|alex|bo)\b", line.casefold())]))),
        ],
    ),
    7: (
        [
            control("opdracht-02", "Introductie en spelregels",
                    "Kijk welke functie je na de introductie aanroept en tel haar uitvoerregels.",
                    "Wijs de definitie en de aanroep van de spelregels aan.",
                    Case("Twee introductieregels en twee spelregels", lambda lines, _: len(lines) == 4)),
            control("opdracht-03", "Status van twee spelers",
                    "Volg de argumenten van beide aanroepen tot aan de print-regel.",
                    "Verander één aanroep zonder de functie te wijzigen.",
                    Case("toon_status toont Nova en 7 levens", has("Nova", "7"), probe='toon_status("Nova", 7)'),
                    Case("toon_status toont Sam en 4 levens", has("Sam", "4"), probe='toon_status("Sam", 4)')),
            control("opdracht-04", "Bonus berekenen met return",
                    "Kijk welke waarde de functie teruggeeft en waar je die bij de score optelt.",
                    "Leg uit wat er verandert als je return door print vervangt.",
                    Case("bereken_bonus(7, 3) geeft 21 terug", ends(21), probe="print(bereken_bonus(7, 3))"),
                    Case("bereken_bonus(4, 2) geeft 8 terug", ends(8), probe="print(bereken_bonus(4, 2))")),
            control("opdracht-05", "Schade berekenen en status tonen",
                    "Volg eerst de teruggegeven schade en daarna wat er met de vijandlevens gebeurt.",
                    "Probeer een aanval die lager is dan de verdediging.",
                    Case("Aanval 10 tegen 4 → 6 schade", ends(6), probe="print(bereken_schade(10, 4))"),
                    Case("Aanval 3 tegen 4 → 0 schade", ends(0), probe="print(bereken_schade(3, 4))")),
        ],
        [
            control("verdieping-01", "Introductie, spelregels en status",
                    "Roep de statusfunctie aan met twee verschillende spelers en vergelijk de uitvoer.",
                    "Leg uit welke gegevens van de aanroep naar de functie gaan.",
                    Case("De uitvoer bevat introductie, spelregels en twee statussen", lambda lines, _: len(lines) >= 4)),
            control("verdieping-02", "Twee aanvalsplannen en een gevecht",
                    "Controleer of beide aanvalsplannen starten met twintig levens. Volg in het gevecht wie nog mag aanvallen.",
                    "Test ook een aanval onder de verdediging en verklaar het verschil tussen de twee opdrachten.",
                    Case("Aanvalsplannen laten 14 en 20 levens over", sequence(14, 20)),
                    Case("Het gevecht toont een winnaar", has("wint"))),
        ],
    ),
}
