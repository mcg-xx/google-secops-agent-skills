---
name: parsing-google-secops-logs
description: Map raw security logs to Google SecOps UDM, develop parser extensions or custom parsers, and troubleshoot parsing errors or incorrect normalized fields. Use for ingestion-time normalization, not YARA-L detection rules.
---

# Parse logs into UDM

Obtain representative redacted raw records, the log type, active parser and extension versions, current UDM output, and desired field mappings. Establish the affected SIEM instance before a live change. Check the actual schema: field type, repeated versus scalar, and requirements for `metadata.event_type` determine whether a mapping is valid. Entity roles such as `principal` and `target` describe participation in the event, not arbitrary source-column names. [UDM overview](https://docs.cloud.google.com/chronicle/docs/event-processing/udm-overview) · [UDM field list](https://docs.cloud.google.com/chronicle/docs/reference/udm-field-list)

## Choose the change

- Use a parser extension when a working base parser needs additional or corrected mappings. Inspect the existing extension first: there is one extension per log type, and changes can affect every source using it. Extensions cannot fix errors in the base parser.
- Use a custom parser when the supported parser does not cover the format or an existing custom parser needs repair. Replacing a default parser also changes how future default-parser improvements reach the tenant; make that tradeoff explicit.
- Use the platform's parser configuration syntax and supported filters, or no-code mapping where it fits. YARA-L rules run downstream and cannot parse raw logs or mutate UDM records. [Parser extensions](https://docs.cloud.google.com/chronicle/docs/event-processing/using-parser-extensions) · [Custom parsers](https://docs.cloud.google.com/chronicle/docs/event-processing/configure-custom-parsers)

Before writing configuration, describe the raw field → UDM field mapping, including type conversion, timestamp timezone, missing values, and repeated-field behavior. Preserve existing mappings unless the requested change replaces them. Do not use blanket replacement of repeated objects to add one value.

For example, suppose a valid base parser handles this synthetic JSON, but omits its client hostname:

```json
{"time":"2026-01-15T08:30:00Z","client_host":"lab-client-1","server_host":"lab-server-2","decision":"allow"}
```

If `client_host` identifies the actor, the proposed extension maps it to `principal.hostname`; it must preserve the base parser's target and event metadata. Test an absent `client_host`, an empty value, a valid hostname, and any record where the base parser already populates that field. Expected output is a mapping specification until platform validation has actually run.

## Validate and activate

Preserve the current definition and version before an authorized edit. Compare representative samples' full UDM output, errors, dropped records, and event counts, including malformed records and existing supported variants. Custom parser tooling offers Preview and Validate before Submit; check the target workflow's actual state transitions. [Parser management and validation](https://docs.cloud.google.com/chronicle/docs/event-processing/configure-custom-parsers)

For **parser extensions, Submit saves and validates the extension, then automatically makes it Live on success**. It is not a save-only or validation-only action. For a draft or no-activation request, keep the extension unsubmitted and use only available preview/sample checks that do not activate it. Do not promise a separate activation gate after Submit. When submission is authorized, inspect the resulting DRAFT, VALIDATING, FAILED or LIVE state and report that state separately from sample output. [Extension submission and lifecycle](https://docs.cloud.google.com/chronicle/docs/event-processing/using-parser-extensions)

After authorized activation, verify a newly ingested sample against the active version. Parser extensions normally affect new ingestion, so do not claim older UDM events changed; historical re-parsing is a separate workflow requiring the documented support path. If validation or live output regresses, restore the saved definition using the target's supported controls and recheck a fresh sample. [Extension behavior and limitations](https://docs.cloud.google.com/chronicle/docs/event-processing/using-parser-extensions)
