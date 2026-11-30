Extension: GEM_ERP_EX_PackageQuantity
Id: GEM-ERP-EX-PackageQuantity
Description: "Diese Extension wird in der Communication-Ressource verwendet. Sie gibt die Anzahl der Packungen an."
* insert StructureDefinition(GEM_ERP_EX_PackageQuantity)
* ^context.type = #element
* ^context.expression = "Communication.payload"
* value[x] only Quantity
* value[x].system = "http://unitsofmeasure.org" (exactly)
* value[x].code = #{Package} (exactly)
