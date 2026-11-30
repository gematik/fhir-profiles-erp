Profile: GEM_ERP_PR_AuditEvent
Parent: AuditEvent
Id: GEM-ERP-PR-AuditEvent
Title: "AuditEvent für die Protokollierung des Zugriffs auf eRezepte"
Description: "Protokolliert die Zugriffe auf E-Rezepte und die zugehörigen Daten im E-Rezept-Fachdienst, damit Versicherte diese einsehen können."
* insert Profile(GEM_ERP_PR_AuditEvent)

* type MS
  * system 1..1
  * system = "http://terminology.hl7.org/CodeSystem/audit-event-type" (exactly)
  * code 1..1
  * code = #rest (exactly)

* subtype 1..1
* action 1..1
* outcome 1..1

* agent MS
  * type 1..1
  * who.identifier 1..1
  * who.identifier only IdentifierTelematikId or IdentifierKvid10
  * who.identifier ^type[0].profile[0] = "http://fhir.de/StructureDefinition/identifier-telematik-id|1.5.4" //TODO: Remove with next minor version
  * who.identifier ^type[0].profile[1] = "http://fhir.de/StructureDefinition/identifier-kvid-10|1.5.4" //TODO: Remove with next minor version
  * name 1..1

* source MS
  * site 1..1
  * site = "E-Rezept Fachdienst" (exactly)
  * observer only Reference(Device)
  * observer.reference 1..1

* entity 1..1 MS
  * what 1..1
  * name 1..1
    * ^short = "KVNR des Patienten, auf den sich das AuditEvent bezieht"
    * ^definition = "KVNR des Patienten, auf den sich das AuditEvent bezieht, verwendet als Filterkriterium, wenn der Patient auf seine Daten zugreift."
  * description 1..1
    * ^short = "E-Rezept-ID"
    * ^definition = "E-Rezept-ID soll eine Beziehung zu den Versicherungsunternehmensdaten haben, wenn der Task bereits gelöscht wurde"
