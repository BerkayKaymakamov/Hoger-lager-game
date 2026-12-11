"""Toets het uitvoerbare deel van lessen 1 t/m 7 vanuit de leerlingrepo."""

import argparse
import ast
import re
import subprocess
import sys
import tempfile

from lessen import LESSONS
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def check(filename, criterion, validate, *, folder, answers=(), edits=(), probe="", observe=None):
    path = folder / filename
    try:
        source = path.read_text(encoding="utf-8")
        tree = ast.parse(source, filename=filename)
        if not tree.body:
            return "○", "Nog leeg."
        with tempfile.TemporaryDirectory() as temporary:
            target = Path(temporary) / filename
            if edits:
                for name, value in edits:
                    assignment = next((node for node in tree.body if isinstance(node, ast.Assign)
                                       and any(isinstance(t, ast.Name) and t.id == name for t in node.targets)), None)
                    if assignment is None:
                        return "○", f"Pas de beginwaarde van {name} zelf aan en test deze situatie."
                    assignment.value = ast.Constant(value)
                source = ast.unparse(tree)
            target.write_text(source + "\n" + probe, encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(target)],
                cwd=ROOT,
                input="".join(answer + "\n" for answer in answers),
                capture_output=True,
                text=True,
                errors="replace",
                timeout=2,
            )
    except FileNotFoundError:
        return "○", "Bestand ontbreekt."
    except SyntaxError as error:
        return "✗", f"Regel {error.lineno}: {error.msg}"
    except subprocess.TimeoutExpired:
        return "✗", "Gestopt na twee seconden. Controleer of je programma blijft draaien."
    except (OSError, UnicodeError) as error:
        return "✗", str(error)

    if result.returncode:
        details = result.stderr.strip().splitlines()
        lines = re.findall(r'line (\d+)', result.stderr)
        prefix = f"Regel {lines[-1]}: " if lines and not edits and not probe else ""
        return "✗", prefix + (details[-1] if details else f"Python stopte met code {result.returncode}.")

    output = [line.strip() for line in result.stdout.splitlines() if line.strip()]
    numbers = [float(n) for n in re.findall(r"(?<![\w.])-?\d+(?:\.\d+)?(?!\w)", "\n".join(output))]
    if observe is not None:
        observe(output)
    if validate(output, numbers):
        return "✓", criterion
    shown = " | ".join(output)[:160] or "(geen uitvoer)"
    return "✗", f"{criterion}. Gezien: {shown}"


def error_hint(report):
    if "was never closed" in report:
        return "Bekijk de genoemde regel en tel de open en gesloten haakjes."
    if "NameError" in report:
        return "Vergelijk de naam op de genoemde regel met de naam die eerder een waarde krijgt. Let op hoofdletters en spelling."
    if report.startswith("Regel"):
        return "Open de genoemde regel en lees de foutmelding. Kijk ook naar de regel erboven."
    if report.startswith("Gestopt na"):
        return "Kijk in een herhaling welke waarde moet veranderen om het programma te laten stoppen."
    return "Bekijk de foutmelding en volg de waarden op de genoemde regel."


def check_lesson(number, args):
    folder = ROOT / f"les-{number:02}"
    complete = True
    for name, controls in zip(("Standaardroute", "Verdieping"), LESSONS[number]):
        if (name == "Standaardroute" and args.verdieping
                or name == "Verdieping" and not (args.verdieping or args.all)):
            continue
        print(f"Les {number} · {name}")
        counts = {"✓": 0, "✗": 0, "○": 0}
        for control in controls:
            print(f"{control.title} [{control.file}]")
            if not control.cases:
                print(f"  ○ Zelf controleren — {control.reflection}")
                counts["○"] += 1
            responses = {}
            for case in control.cases:
                status, report = check(control.file, case.label, case.matches, folder=folder,
                                       answers=case.answers, edits=case.edits, probe=case.probe,
                                       observe=(lambda lines: responses.setdefault(case.response_group, []).append(lines[-1] if lines else ""))
                                       if case.response_group else None)
                print(f"  {status} {case.label} — {report.removeprefix(case.label + '. ') if status != '✓' else 'Uitvoer klopt.'}")
                print(f"    Volgende stap → {case_hint(status, report, control)}")
                counts[status] += 1
                if status == "○" and report in ("Nog leeg.", "Bestand ontbreekt."):
                    break
            for group, outputs in responses.items():
                expected = 3 if group == "toegang" else 4
                if len(outputs) != expected:
                    continue
                if group == "toegang":
                    distinct = outputs[0] != outputs[1] and outputs[1] == outputs[2]
                    criterion = "11 toont een andere reactie dan 12 en 13"
                else:
                    distinct = len(set(outputs)) == 4
                    criterion = "Elke menukeuze toont een eigen reactie"
                status = "✓" if distinct else "✗"
                counts[status] += 1
                print(f"  {status} {criterion}")
                if not distinct:
                    print(f"    Volgende stap → {control.hint}")
        print(f"{counts['✓']} geslaagd · {counts['✗']} met probleem · {counts['○']} open of zelf controleren.\n")
        complete &= not (counts["✗"] or counts["○"])
    return 0 if complete else 1


def case_hint(status, report, control):
    if status == "✓":
        return control.reflection
    if report == "Nog leeg.":
        return "Begin met de eerste programmeerstap in het werkboek."
    if report == "Bestand ontbreekt.":
        return "Open of maak het genoemde bestand in je lesmap."
    if "EOFError" in report:
        return "Je programma vroeg meer antwoorden dan deze test gaf. Volg wanneer de invoer moet stoppen."
    if "NameError" in report or "was never closed" in report or report.startswith(("Regel", "Gestopt na")):
        return error_hint(report)
    return control.hint


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("les", choices=[f"les{n}" for n in range(1, 8)])
    route = parser.add_mutually_exclusive_group()
    route.add_argument("--verdieping", action="store_true")
    route.add_argument("--all", action="store_true", help="Controleer beide routes.")
    args = parser.parse_args()

    return check_lesson(int(args.les[3:]), args)


if __name__ == "__main__":
    raise SystemExit(main())
