Profile: GEM_ERP_PR_Bundle_OP_Accept
Parent: Bundle
Id: GEM-ERP-PR-Bundle-OP-Accept
Description: "Antwort der $accept-Operation: Bundle mit dem Task und dem qualifiziert signierten E-Rezept."
* insert StructureDefinition(GEM_ERP_PR_Bundle_OP_Accept)

* type = #collection (exactly)
* entry 2..2
* entry ^slicing.discriminator.type = #type
* entry ^slicing.discriminator.path = "resource"
* entry ^slicing.rules = #closed
* entry ^slicing.description = "Die Aufgabe und das QES signierte Bundle."

* entry contains erxTask 1..1 and erxBinary 1..1

* entry[erxTask].resource only GEM_ERP_PR_Task
* entry[erxBinary].resource only GEM_ERP_PR_Binary