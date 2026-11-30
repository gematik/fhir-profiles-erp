Instance: ExampleOperationActivateParametersInput
InstanceOf: Parameters
Title: "Example Activate operation input parameters"
Description: "Beispiel für die Eingabeparameter der $activate-Operation mit dem QES-signierten E-Rezept"
Usage: #example
* parameter[+].name = "ePrescription"
* parameter[=].resource = PrescriptionBinary

Instance: ExampleOperationActivateError
InstanceOf: OperationOutcome
Title: "Example Activate operation error response"
Description: "Beispiel für eine Fehlerantwort der $activate-Operation bei unbekanntem Profil"
Usage: #example
* issue[+]
  * severity = #error
  * code = #invalid
  * details.text = "unknown or unexpected profile"
  * diagnostics = "Unable to determine profile type from name: https://fhir.kbv.de/StructureDefinition/KBV_PR_ERP_Bundle"