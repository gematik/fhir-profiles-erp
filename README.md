# E-Rezept-Workflow FHIR-Profiles

## Table of Contents

- [About](#about)
- [Getting Started](#getting_started)
- [Usage](#usage)
- [License](#license)
- [Additional Notes and Disclaimer from gematik GmbH](#additional-notes-and-disclaimer-from-gematik-gmbh)

## About <a name = "about"></a>

This Repo contains the fsh files to the published E-Rezept Worklow files on <https://simplifier.net/erezept-workflow> and a script to validate them.

### Release Notes
See [ReleaseNotes.md](./ReleaseNotes.md) for all information regarding the (newest) releases.

## Getting Started <a name = "getting_started"></a>

1. Clone this project to your local machine.
2. Install Sushi.
3. Run the sushi command to build the resource.

### Installing

To install Sushi:

```bash
npm i -g fsh-sushi
```

This will install:

- Sushi from <https://github.com/FHIR/sushi>

### Building the resources

After successfull installation run to build the resources:

```bash
sushi ./Resources
```

### Negative Beispiele

Die [FSH-Testfälle](tests/fsh/) bleiben getrennt von den regulären Beispielen.
Für jeden Test steht im [Testplan](tests/profiles/tests.json) unter der Profil-URL
der von SUSHI erzeugte Dateiname als `source`, dazu `valid: false` und eine
Beschreibung im Format `Constraint-Key – Fehlerbeschreibung`.

Der lokale Build läuft mit `fhirscripts build pipeline`. Die CI verwendet dieselben
zwei Aufrufe von [scripts/profile-tests.py](scripts/profile-tests.py).

1. `python3 scripts/profile-tests.py prepare` kompiliert die Testfälle mit SUSHI
   unter `build/profile-tests/`. Nach erfolgreicher Generierung wird dieser
   Unterordner gelöscht. Bei Fehlern bleibt er bis zum nächsten `prepare` erhalten.
   Git ignoriert `/build/`. Die im Testplan aufgeführten JSON-Dateien
   werden nach `tests/profiles/` kopiert und für Liquid unter `input/data/` bereitgestellt. Für die XML-Ansicht nutzt
   `scripts/ProfileXml.java` die FHIR-R4-Bibliothek aus `input-cache/publisher.jar`
   und prüft das Ergebnis durch erneutes Einlesen. Dafür wird ein JDK ab 17 benötigt.
2. Der IG Publisher validiert die Testfälle und schreibt `tests/profiles/tests.out.json`.
3. `python3 scripts/profile-tests.py results` ergänzt Status und Fehlermeldungen
   in `output/de/negative-examples.html` sowie in `output/full-ig.zip`.
   Python aktualisiert das Archiv mit `zipfile`. Ein externes ZIP-Programm entfällt.
   Bei abweichender Gültigkeit schlägt der Schritt fehl.

`valid: false` prüft die Ungültigkeit. Der angegebene Constraint-Key dient der
Dokumentation und wird dabei nicht automatisch abgeglichen.

## License

Copyright 2022-2025 gematik GmbH

Apache License, Version 2.0

See the [LICENSE](./LICENSE) for the specific language governing permissions and limitations under the License

## Additional Notes and Disclaimer from gematik GmbH

1. Copyright notice: Each published work result is accompanied by an explicit statement of the license conditions for use. These are regularly typical conditions in connection with open source or free software. Programs described/provided/linked here are free software, unless otherwise stated.
2. Permission notice: Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:
    1. The copyright notice (Item 1) and the permission notice (Item 2) shall be included in all copies or substantial portions of the Software.
    2. The software is provided "as is" without warranty of any kind, either express or implied, including, but not limited to, the warranties of fitness for a particular purpose, merchantability, and/or non-infringement. The authors or copyright holders shall not be liable in any manner whatsoever for any damages or other claims arising from, out of or in connection with the software or the use or other dealings with the software, whether in an action of contract, tort, or otherwise.
    3. The software is the result of research and development activities, therefore not necessarily quality assured and without the character of a liable product. For this reason, gematik does not provide any support or other user assistance (unless otherwise stated in individual cases and without justification of a legal obligation). Furthermore, there is no claim to further development and adaptation of the results to a more current state of the art.
3. Gematik may remove published results temporarily or permanently from the place of publication at any time without prior notice or justification.
4. Please note: Parts of this code may have been generated using AI-supported technology. Please take this into account, especially when troubleshooting, for security analyses and possible adjustments.