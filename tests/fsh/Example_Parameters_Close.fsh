Instance: INV-C-workflow-parameters-close-medication-exists
InstanceOf: GEM_ERP_PR_PAR_CloseOperation_Input
Usage: #example
Title: "UNGÜLTIG: Medication fehlt trotz Referenz (close)"
Description: "Gezielter Negativtest fuer workflow-parameters-close-medication-exists"
* parameter[rxDispensation]
  * name = "rxDispensation"
  * part[medicationDispense]
    * name = "medicationDispense"
    * resource = Example-MedicationDispense

Instance: INV-C-workflow-parameters-close-dispense-medication-references
InstanceOf: GEM_ERP_PR_PAR_CloseOperation_Input
Usage: #example
Title: "UNGÜLTIG: Medication-Referenz stimmt nicht überein (close)"
Description: "Gezielter Negativtest fuer workflow-parameters-close-dispense-medication-references"
* parameter[rxDispensation]
  * name = "rxDispensation"
  * part[medicationDispense]
    * name = "medicationDispense"
    * resource = Example-MedicationDispense
  * part[medication]
    * name = "medication"
    * resource = SimpleMedication
