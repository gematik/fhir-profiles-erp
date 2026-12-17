Instance: ExampleDispenseInputParameters
InstanceOf: GEM_ERP_PR_PAR_DispenseOperation_Input
Usage: #example
Title: "Einfache Dispensierung (dispense)"
Description: "Beispiel für Eingabeparameter der Dispense-Operation mit einfacher Medikamentenabgabe"
* parameter[rxDispensation]
  * name = "rxDispensation"
  * part[medicationDispense]
    * name = "medicationDispense"
    * resource = Example-MedicationDispense
  * part[medication]
    * name = "medication"
    * resource = SumatripanMedication

Instance: ExampleDispenseInputParametersMultipleMedicationDispenses
InstanceOf: GEM_ERP_PR_PAR_DispenseOperation_Input
Usage: #example
Title: "Dispensierung mit mehreren MedicationDispenses (dispense)"
Description: "Beispiel für Eingabeparameter der Dispense-Operation mit mehreren Medikamentenabgaben"
* parameter[rxDispensation][+]
  * name = "rxDispensation"
  * part[medicationDispense]
    * name = "medicationDispense"
    * resource = Example-MedicationDispense
  * part[medication]
    * name = "medication"
    * resource = SumatripanMedication
* parameter[rxDispensation][+]
  * name = "rxDispensation"
  * part[medicationDispense]
    * name = "medicationDispense"
    * resource = Example-MedicationDispense-2
  * part[medication]
    * name = "medication"
    * resource = SimpleMedication

Instance: ExampleDispenseInputParametersKombipackung
InstanceOf: GEM_ERP_PR_PAR_DispenseOperation_Input
Usage: #example
Title: "Dispensierung für Kombipackung (dispense)"
Description: "Beispiel für Eingabeparameter der Dispense-Operation für eine Kombipackung"
* parameter[rxDispensation]
  * name = "rxDispensation"
  * part[medicationDispense]
    * name = "medicationDispense"
    * resource = Example-MedicationDispense-Kombipackung
  * part[medication]
    * name = "medication"
    * resource = Medication-Kombipackung


/*
Instance: INVALID-ExampleDispenseInputParametersWithoutMedication
InstanceOf: GEM_ERP_PR_PAR_DispenseOperation_Input
Usage: #example
Title: "Example Dispense Parameters"
* parameter[rxDispensation]
  * name = "rxDispensation"
  * part[medicationDispense]
    * name = "medicationDispense"
    * resource = Example-MedicationDispense-Without-Medication

Instance: INVALID-ExampleDispenseInputParametersNoParts
InstanceOf: GEM_ERP_PR_PAR_DispenseOperation_Input
Usage: #example
Title: "Example Dispense Parameters"
* parameter[rxDispensation]
  * name = "rxDispensation"

Instance: INVALID-ExampleDispenseInputParametersReferenceWrong
InstanceOf: GEM_ERP_PR_PAR_DispenseOperation_Input
Usage: #example
Title: "Example Dispense Parameters"
* parameter[rxDispensation]
  * name = "rxDispensation"
  * part[medicationDispense]
    * name = "medicationDispense"
    * resource = Example-MedicationDispense
  * part[medication]
    * name = "medication"
    * resource = SimpleMedication

Instance: INVALID-ExampleDispenseInputParametersReferenceWrongMultiple
InstanceOf: GEM_ERP_PR_PAR_DispenseOperation_Input
Usage: #example
Title: "Example Dispense Parameters"
* parameter[rxDispensation][+]
  * name = "rxDispensation"
  * part[medicationDispense]
    * name = "medicationDispense"
    * resource = Example-MedicationDispense
  * part[medication]
    * name = "medication"
    * resource = Medication-Without-Strength-Code
* parameter[rxDispensation][+]
  * name = "rxDispensation"
  * part[medicationDispense]
    * name = "medicationDispense"
    * resource = Example-MedicationDispense-2
  * part[medication]
    * name = "medication"
    * resource = SumatripanMedication
*/