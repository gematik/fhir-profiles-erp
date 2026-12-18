# Negative Beispiele

Negative Beispiele sind absichtliche Validator-Testfälle und keine gültigen Nutzungsempfehlungen.

## Kategorien

| Kategorie | Bedeutung | Marker |
| --- | --- | --- |
| Gezielt ungültig | Verletzt gezielt eine Error-Invariante. | `INV-C-<ConstraintKey>[-<Ressourcentyp>][-<nn>-of-<gesamt>]` |
| Allgemein ungültig | Testet einen Fehlerfall ohne festgelegten Einzel-Constraint. | `INV-<Beschreibung>-<ResourceType>` oder Legacy `INVALID-*` |
| Unsupported | Demonstriert fachlich nicht unterstützte Elemente oder Features. | `Unsupported-*` |
| Warning | Demonstriert eine Warnung und keinen Error. | `Warning-*` oder `W-*` |
| Regulär | Unterstützter, valider Anwendungsfall. | kein Negativmarker |

Im Publisher wird der FHIR-Ressourcentyp dem FSH-Instanznamen vorangestellt, zum Beispiel:

`MedicationDispense-INV-C-workflow-abgabeDatumsFormat-MedicationDispense-01-of-02.json`

Die optionale Typangabe steht nach dem Constraint-Key. Für längere FHIR-Namen sind die kurzen Typen `Dispense`, `Request` und `Statement` erlaubt, damit die FSH-Instanz innerhalb des FHIR-ID-Limits bleibt; der generierte Dateiname trägt weiterhin den vollständigen Ressourcentyp voran. Beispiel: `INV-C-DosageDoseValueNotNegative-Dispense` wird zu `MedicationDispense-INV-C-DosageDoseValueNotNegative-Dispense.json`. Eine optionale Nummerierung folgt dem Typmarker, falls vorhanden.

Legacy-Namen wie `INVALID-*`, `Invalid-*` und `INV-*` werden weiterhin erkannt. Warnungs- und Unsupported-Beispiele werden nicht in regulären Beispielübersichten geführt. Der öffentliche Artefaktbestand kann sie einzeln zeigen, solange die Kategorie-Dokumentation dies eindeutig kennzeichnet.

## Constraint-Matrix

Die Matrix wird aus den generierten `StructureDefinition-*.json`-Artefakten und den kanonischen Beispieldateinamen erstellt:

{{negative-example-matrix}}

## Automatisierte Prüfung

Nach SUSHI und IG Publisher prüft `scripts/check-negative-examples.py`:

- gezielte `INV-C-*`-Beispiele lösen den im Dateinamen erwarteten Constraint-Key aus;
- allgemeine `INV-*`/Legacy-Negativbeispiele erhalten einen Error;
- reguläre Beispiele erhalten keinen unerwarteten Error;
- für jede Error-Constraint existiert mindestens ein gezieltes Negativbeispiel;
- fehlende oder unlesbare QA-Artefakte führen zu einem Fehler.

Der Check liest `output/qa.xml` und unterstützt optional JSON-Validatorausgaben über `--validation-json`. Das Build-Skript und die CI brechen bei fehlenden Tests oder unerwarteten Errors ab.
