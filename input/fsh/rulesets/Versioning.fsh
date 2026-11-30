// General rule for to handle versions for all structure definitions
Alias: $version = 1.6.5

RuleSet: MetaDate(element)
* {element} = "2026-12-01"

RuleSet: MetaVersion(element)
* {element} = $version

RuleSet: Versioning
* ^status = #active
* insert MetaVersion(^version)
* insert MetaDate(^date)
// * ^version = $version
// * ^date = "2026-12-01"

RuleSet: OperationVersioning
* status = #active
* insert MetaVersion(version)
* insert MetaDate(date)
// * version = $version
// * date = "2026-12-01"

// Dates for Examples (Date of actual release)
RuleSet: Date(field)
* {field} = "2026-07-01"

RuleSet: DateTime(field)
* {field} = "2026-07-01T15:29:00+00:00"

RuleSet: DateTimeStamp(field)
* {field} = "2026-07-01T15:29:00.434+00:00"

RuleSet: DateTimeStampPlus1Hr(field)
* {field} = "2026-07-01T16:44:00.434+00:00"

// Rules to set meta.profile in profiles and instances
RuleSet: PackageMetaProfileExactly(profile)
* meta.profile[workflowProfile] = "https://gematik.de/fhir/erp/{profile}|1.6" (exactly)
