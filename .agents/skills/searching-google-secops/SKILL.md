---
name: searching-google-secops
description: Write or troubleshoot Google SecOps SIEM UDM searches, statistical queries, and bounded threat hunts, including empty or incomplete results. Use for querying telemetry rather than creating persistent detection rules or searching SOAR cases.
---

# Search Google SecOps telemetry

Identify the SIEM instance, question, event-time interval and timezone, data access scope, and available UDM fields. Inspect a representative normalized record instead of assuming a vendor field became `principal` or `target`. Use UDM Lookup or the schema for discovery, then the tenant's supported search syntax. Keep SIEM telemetry searches distinct from SOAR case searches. [Understand search](https://docs.cloud.google.com/chronicle/docs/investigation/udm-search) · [Search syntax](https://docs.cloud.google.com/chronicle/docs/investigation/search-syntax-reference)

## Build the smallest useful query

Start with selective event or log types and a known entity. For synthetic login events whose user is mapped to `principal.user.userid`, this filter selects the specified user; it says nothing about whether the login succeeded:

```text
metadata.event_type = "USER_LOGIN"
principal.user.userid = "analyst@example.com"
```

Set a bounded event-time range in the UI or API request. Determine success or failure from the actual source's normalized fields before adding a result filter. Enumerated fields require supported enum values, not regex patterns. Check repeated-field semantics before combining predicates or counting values. [Search best practices](https://docs.cloud.google.com/chronicle/docs/investigation/udm-search-best-practices)

For counts by user over that selected interval, a statistical search can use:

```text
metadata.event_type = "USER_LOGIN"
principal.user.userid != ""

match:
  principal.user.userid

outcome:
  $event_count = count(metadata.id)

order:
  $event_count desc
```

This counts events, not distinct humans or authentication sessions. State how duplicates, missing values, repeated fields, and grouping affect the requested metric. Search and detection rules share YARA-L concepts but have different supported sections and window syntax; do not paste a full `rule { ... condition: ... }` into Search. For continuous detection, use [Write detections](../writing-google-secops-detections/SKILL.md). [Statistical searches](https://docs.cloud.google.com/chronicle/docs/investigation/statistics-aggregations-in-udm-search)

## Interpret results

Record the executed query, effective time range, access scope, completion state, row limits and warnings before interpreting results. A draft query is not an executed search. A running or truncated result is not an exhaustive count. Use pagination or supported result retrieval where required, and distinguish a preview sample from a population total.

For no matches, first check field values and event-time selection, then data access and data availability. Ingesting an old record today does not put its event timestamp in today's search window. Raw logs can be available before normalized events. Route missing raw delivery to [Ingestion](../ingesting-google-secops-logs/SKILL.md), and incorrect UDM mappings to [Parsing](../parsing-google-secops-logs/SKILL.md). [Data availability](https://docs.cloud.google.com/chronicle/docs/investigation/expected-data-availability-for-search)

Return the query with assumptions and bounds, then summarize only inspected results. For an investigation, preserve relevant event IDs and timestamps for later pivots without treating an empty bounded search as proof that no compromise occurred.
