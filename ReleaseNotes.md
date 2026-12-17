<img align="right" width="250" height="47" src="./Resources/images/gematik_logo.png" /> <br />    
 
# Release Notes E-Rezept Workflow

## Release 1.7.5 (2027-02-23)

## Release 1.6.5 (2026-11-27)
- `Dependencies`: Aktualisierung der Abhängigkeiten von ePA Medication zu TI-Common 1.4.1 um die Bugfixes für die strukturierte Dosierung zu beziehen (de.fhir.medication 1.0.8)
- Entfernen von GEM_ERP_PR_AccessCode und GEM_ERP_PR_Secret, da TI-Common die Profile TIFlowAccessCode und TIFlowSecret mit gleicher SID bereitstellt
- `Geändert:` In den Profilen und Extensions werden die Identifier-Profile aus de.basisprofil.r4 (`identifier-kvid-10`, `identifier-telematik-id`, `identifier-iknr`) sowie die Extension `normgroesse` auf Version `1.5.4` gepinnt, da über die Abhängigkeiten mehrere Versionen von de.basisprofil.r4 geladen werden. Die Strukturen der Profile ändern sich dadurch nicht.
- `Geändert:` Im Logical Model `GEM_ERP_LOG_MedicationDispense` ist `angabeAbgebendeInstutition` jetzt vom Typ `Identifier`.

### Beispiele
- `Geändert:` Referenzen in den Beispielen wurden korrigiert
- `Neu:` Beispiele für `GEM_ERP_PR_Communication_Representative` und die Ausgabeparameter der Operationen $create, $activate, $accept und $close

## Release 1.6.4 (2026-06-16)
- `Dependencies`: Aktualisierung der Abhängigkeiten auf die neueste Version von ePA Medication 1.3.4 mit Bugfix für strukturierte Dosierung (de.medication 1.0.7)

## Release 1.6.3 (2026-06-15)
- `Dependencies`: Aktualisierung der Abhängigkeiten auf die neueste Version von ePA Medication 1.3.3 mit Bugfix für strukturierte Dosierung (de.medication 1.0.5)

## Release 1.6.2 (2026-04-14)
- `Dependencies`: Aktualisierung der Abhängigkeiten auf die neueste Version von ePA Medication 1.3.2 mit Bugfix für strukturierte Dosierung (de.medication 1.0.4)

## Release 1.6.1 (2025-12-19)
- `Dependencies`: Aktualisierung der Abhängigkeiten auf die neueste Version von ePA Medication 1.3.0

## Release 1.6.0 (2025-09-30)

- `(breaking) Geändert:` alle Angaben von meta.profile müssen die Version `1.6` als Suffix setzen

### Profiländerungen
- `Neu:` Einführung eines generischen und abstrakten Communication-Profils. Dadurch können Spezifikationen für alle Elemente zentral gepflegt werden. Bestehende Communication-Profile leiten davon ab und übernehmen die definierten Eigenschaften. Dies hat keine Auswirkungen auf Strukturen bestehender Communictaion Profile.
- `Entfernt:` Nicht genutzte Extension `GEM_ERP_EX_SubstitutionAllowedType` entfernt.
- `Entfernt:` Nicht verwendetes Profil `GEM-ERP-PR-BfArMApproval` entfernt.
- `Ersetzt:` Profil `GEM-ERP-PR-Prescriptionid` durch `EPrescriptionId` aus dem ti.common-Paket ersetzt. Dies wirkt sich nicht in der Struktur der Instanz aus.
- `Geändert:` Das Task-Profil verwendet nun das Identifier-Profil `GEM_ERP_PR_Secret`. Dies wirkt sich nicht in der Struktur der Instanz aus.

### Strukturierte Dosierungen
- `Neu:` mit dem Profil `GEM_ERP_PR_MedicationDispense` ist es nun möglich strukturierte Angaben zur Dosierung zu tätigen. Informationen zur Verwendung können im [Medication IG](https://ig.fhir.de/igs/medication/1.0.0/) der HL7 Deutschland eingesehen werden
- `(breaking) Geändert:` der constraint `workflow-dosageExtensionBeiDosierung` in `GEM_ERP_PR_MedicationDispense` erfordert die Angabe der Extensions für strukturierte Dosierungen, wenn eine Angabe zur Dosierung erfolgt ist.

### Operationsanpassungen
- `(breaking) Geändert:` Die $dispense Operation antwortet bei erfolgreichem Einstellen der Dispensierinformationen
- `Entfernt:` DispenseOperation enthält nun keine output parameter mehr
- `Entfernt:` Profil GEM_ERP_PR_PAR_DispenseOperation_Output wurde entfernt

### Terminologieänderungen
- `(Breaking) Geändert:` Neue Display-Werte für Flowtypes im CodeSystem `GEM_ERP_CS_FlowType`.
- `Übersetzt:` Elementbezeichnungen und -definitionen wurden vollständig ins Deutsche übersetzt.

 
## Release 1.5.0 (2025-04-10)

### Breaking Changes
- `breaking-change` new meta.profile Version 1.5
- `breaking-change` new dependencies:
	- de.basisprofil.r4
	- de gematik.epa.medication
	- de gematik.terminology

### Profile Changes
- `new profile` GEM_ERP_PR_Communication_DiGA, used by Health Care Provider to interact with Patient concerning DiGA Prescriptions
- `retired profile` retired GEM_ERP_PR_Communication_InfoReq as it is not allowed
- `removed` Removed $create and $activate Input Parameter Profiles and in OperationDefinitions
- `removed` EPADosage for GEM_ERP_PR_Medication.dosageInstruction
- `added` Add Flag for Task to identify a Task redeemable in the EU

### Terminology Changes
- `removed` Removed unused GEM_ERP_VS_PerformerType
- `removed` Removed unused Code in GEM_ERP_CS_DocumentType

### Changed
- `changed` Remove Dependency for KBV Packages
- `changed` Add Must Supports in GEM_ERP_PR_Medication

## Release 1.4.0 (2024-07-15)

### Allgemeine Änderungen
- Anheben der Abhängigkeit "de.basisprofil.r4" auf 1.5.0
- Vollständige Abbildung der OperationDefinitions
- Hinzufügen von Beispielen

### Änderungen für ePA/eML
- MedicationDispense basiert auf ePA-MedicationDispense
- Einführung einer Workflow Medication basierend auf ePA-Medication
- Änderung der API für $close und $dispense (s. OperationDefinitions und dazugehörige Parametersprofile)

### Änderungen für DiGA
- Einführen einer DiGA-MedicationDispense zur Abgabe eines Freischaltcodes für DiGAs
- Einführung zwei neuer Extensions zur Angabe von Freischaltcode und eines universal Deep Links
- Einführung neuer Flow-Type 162 für DiGAs
- Neuer Organisationstyp_oid für Kostenträger
- Änderungen Communication_DispReq zur Zuweisung von DiGAS an Kostenträger

### Patch Changes
#### Änderungen von 1.4.2 zu 1.4.3
- Entfernen von meta.profile 1..1 für $create und $activate input Parameters

#### Änderungen von 1.4.1 zu 1.4.2
- Verbesserungen der FHIR-Path Expressions in Constraints
- Neue Constraints für die Operationen $close und $dispense

#### Änderungen von 1.4.0 zu 1.4.1
- Entfernen veralteter KBV-FOR-PKV Identifier
- Fix URLs für Extensions DeepLink and RedeemCode
- Setzen des Identifiers für DiGA-Abgabedaten auf PZN