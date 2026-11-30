Instance: ExampleCreateOutputParameters
InstanceOf: GEM_ERP_PR_PAR_CreateOperation_Output
Usage: #example
Title: "Beispiel Create-Ausgabeparameter"
Description: "Beispiel für die Ausgabeparameter der Create-Operation mit dem neu erstellten Task"
* parameter[return]
  * name = "return"
  * resource = TaskInCreatedState

Instance: ExampleActivateOutputParameters
InstanceOf: GEM_ERP_PR_PAR_ActivateOperation_Output
Usage: #example
Title: "Beispiel Activate-Ausgabeparameter"
Description: "Beispiel für die Ausgabeparameter der Activate-Operation mit dem aktivierten Task"
* parameter[return]
  * name = "return"
  * resource = TaskInReadyState

Instance: ExampleAcceptOutputParameters
InstanceOf: GEM_ERP_PR_PAR_AcceptOperation_Output
Usage: #example
Title: "Beispiel Accept-Ausgabeparameter"
Description: "Beispiel für die Ausgabeparameter der Accept-Operation mit dem Bundle aus Task und QES-signiertem E-Rezept"
* parameter[return]
  * name = "return"
  * resource = Bundle-AcceptOperation

Instance: ExampleCloseOutputParameters
InstanceOf: GEM_ERP_PR_PAR_CloseOperation_Output
Usage: #example
Title: "Beispiel Close-Ausgabeparameter"
Description: "Beispiel für die Ausgabeparameter der Close-Operation mit der Quittung"
* parameter[return]
  * name = "return"
  * resource = ReceiptBundleQuittung
