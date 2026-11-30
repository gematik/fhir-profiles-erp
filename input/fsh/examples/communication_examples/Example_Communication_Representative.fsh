Instance: Communication_Representative
InstanceOf: GEM_ERP_PR_Communication_Representative
Title: "Nachricht eines Versicherten an seinen Vertreter"
Description: "Beispiel für eine Nachricht, die ein Versicherter im Zusammenhang mit einem E-Rezept an seinen Vertreter sendet"
Usage: #example
* id = "1f3a8c2e-6b4d-4e9a-b7c5-0d2e3f4a5b6c"
* basedOn = Reference(TaskInReadyState)
* status = #unknown
* sender.identifier.system = $identifier-kvid-10
* sender.identifier.value = "X123456789"
* recipient.identifier.system = $identifier-kvid-10
* recipient.identifier.value = "X234567890"
* insert DateTimeStamp(sent)
* payload.contentString = "Kannst du das Rezept bitte für mich in der Apotheke einlösen?"
