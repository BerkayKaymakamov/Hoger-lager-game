# Programmeren met Python

Deze repository hoort bij Programmeren klas 4 werkboek. Extra naslagwerk kan worden gevonden op [Digitale Toledo](digitaletoledo.nl).

Open deze repository in GitHub Codespaces via **Code → Codespaces → Create codespace**.

- **`les-01/` t/m `les-07/`** bevatten je werkbestanden. Volg de opdracht in je werkboek en werk in het bestand met dezelfde naam. Staat er dat je een bestand moet aanmaken? Open het als het al klaarstaat.
- **`checks/`** bevat de voorbeelden voor de controleopdrachten. Voorspel de uitkomst voordat je op Run klikt. Bij `check-03.py` en `les-01/opdracht-fouten.py` onderzoek je bewust een foutmelding.

Open een Python-bestand en klik rechtsboven op **Run Python File**. Je kunt het ook starten vanuit de terminal, bijvoorbeeld met `python les-01/opdracht-02.py`.

## Lessen 1 t/m 7 controleren

In deze repo is een eerste poging gemaakt voor auto-tests voor leerlingen. Je kunt deze checks doen door in de terminal een commando te typen. Vervang `les1` door `les2` t/m `les7` voor een andere les:

- `python test/test.py les1` voor de standaardroute
- `python test/test.py les1 --verdieping` voor verdieping
- `python test/test.py les1 --all` voor beide routes, met een eigen resultaat per route

De tests controleren de huidige uitvoer en melden Python-fouten of een
tijdslimiet. Voorspellingen, uitleg en wijzigingen met andere testwaarden
bespreek je met de docent.

Na elke controle staat bij **Volgende stap** een aanwijzing om zelf verder te zoeken of een vraag om je uitkomst te verklaren. Dit is de eerste keer dat we die gebruiken, het kan dus nog zijn dat hier fouten of onduidelijkheden in zitten. 

Bij sommige open taken staat **Zelf controleren**, bijvoorbeeld een quiz waarvoor je zelf het juiste antwoord kiest. Bij tests met vaste invoer volgt de volgorde de stappen uit het werkboek. Voor enkele grensgevallen gebruikt de test een tijdelijke kopie waarin een opgegeven beginwaarde wordt aangepast.
