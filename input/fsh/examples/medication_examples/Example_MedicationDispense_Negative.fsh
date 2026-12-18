Instance: INV-C-workflow-abgabeDatumsFormat
InstanceOf: GEM_ERP_PR_MedicationDispense
Usage: #example
Title: "UNGÜLTIG: MedicationDispense mit unvollstaendigem Abgabedatum"
Description: "Gezielter Negativtest fuer workflow-abgabeDatumsFormat"
* identifier[prescriptionID].value = "160.000.033.491.280.78"
* subject.identifier.system = $identifier-kvid-10
* subject.identifier.value = "X123456789"
* performer.actor.identifier.system = $identifier-telematik-id
* performer.actor.identifier.value = "3-SMC-B-Testkarte-883110000095957"
* whenHandedOver = "2026-01"
* medicationReference = Reference(SumatripanMedication)

Instance: INV-C-workflow-dosageExtensionBeiDosierung
InstanceOf: GEM_ERP_PR_MedicationDispense
Usage: #example
Title: "UNGÜLTIG: MedicationDispense mit Dosage-Element ohne Extensions"
Description: "Gezielter Negativtest fuer workflow-dosageExtensionBeiDosierung; die textuelle Dosage vermeidet weitere strukturierte Dosage-Constraints."
* identifier[prescriptionID].value = "160.000.033.491.280.78"
* subject.identifier.system = $identifier-kvid-10
* subject.identifier.value = "X123456789"
* performer.actor.identifier.system = $identifier-telematik-id
* performer.actor.identifier.value = "3-SMC-B-Testkarte-883110000095957"
* insert Date(whenHandedOver)
* medicationReference = Reference(SumatripanMedication)
* dosageInstruction[+].text = "Dosage test"

Instance: INV-C-DosageDoseValueNotNegative-Dispense
InstanceOf: GEM_ERP_PR_MedicationDispense
Usage: #example
Title: "Invalid (Dispense): negative dose"
Description: "doseQuantity.value -1"
* identifier[prescriptionID].value = "160.000.033.491.280.78"
* subject.identifier.system = $identifier-kvid-10
* subject.identifier.value = "X123456789"
* performer.actor.identifier.system = $identifier-telematik-id
* performer.actor.identifier.value = "3-SMC-B-Testkarte-883110000095957"
* insert Date(whenHandedOver)
* medicationReference = Reference(SumatripanMedication)
* insert RenderedDosageText("-1-0-0-0 Stück")
* dosageInstruction[+]
  * timing.repeat
    * frequency = 1
    * period = 1
    * periodUnit = #d
    * when = #MORN
  * doseAndRate.doseQuantity = -1 $kbv-dosiereinheit#1 "Stück"

Instance: INV-C-TimingBoundsDurationPositive-Request
InstanceOf: GEM_ERP_PR_MedicationDispense
Usage: #example
Title: "Invalid (Request): negative duration"
Description: "boundsDuration.value -3 d"
* identifier[prescriptionID].value = "160.000.033.491.280.78"
* subject.identifier.system = $identifier-kvid-10
* subject.identifier.value = "X123456789"
* performer.actor.identifier.system = $identifier-telematik-id
* performer.actor.identifier.value = "3-SMC-B-Testkarte-883110000095957"
* insert Date(whenHandedOver)
* medicationReference = Reference(SumatripanMedication)
* insert RenderedDosageText("für -3 Tage: 1-0-0-0 Stück")
* dosageInstruction[+]
  * timing.repeat
    * frequency = 1
    * period = 1
    * periodUnit = #d
    * when = #MORN
    * boundsDuration = -3 $cs-ucum#d "Tag(e)"
  * doseAndRate.doseQuantity = 1 $kbv-dosiereinheit#1 "Stück"