---
name: ingesting-google-secops-logs
description: Configure or troubleshoot Google SecOps SIEM log ingestion through feeds, collectors, or ingestion APIs, and trace missing or delayed raw logs and UDM events. Use for telemetry delivery, not SOAR alert connectors.
---

# Ingest Google SecOps logs

Identify the SIEM instance, region, source product, log type, ingestion method, and desired result. A feed collects telemetry for SIEM; a SOAR connector imports alerts into case workflows. For the latter, use [Troubleshoot SOAR connectors](../troubleshooting-google-secops-connectors/SKILL.md). Check the source's supported ingestion guide before choosing a feed, Bindplane collector, direct cloud integration, or Chronicle API ingestion method. Existing forwarder deployments need their own configuration and version context. [Ingestion overview](https://docs.cloud.google.com/chronicle/docs/secops/secops-ingestion)

## Configure a delivery path

- Start with a synthetic or redacted record and its expected log type. Resolve source location, authentication, collection interval, format, compression, and required access from the source-specific guide. Prefer an existing supported parser over inventing a custom log type.
- For an authorized live edit, preserve the current feed or collector configuration and record its instance and object ID. Limit the change to the requested source and destination. Treat enabling collection, changing a starting offset, replaying history, and deleting source objects as separate effects; don't infer them from a request to draft configuration.
- Verify collection diagnostics and errors, then locate the representative raw record and normalized UDM event in the same instance. A healthy feed or accepted API request alone does not establish searchable UDM. Use [the API skill](../using-google-secops-api/SKILL.md) when authentication or endpoint selection is the blocker. [Feeds UI](https://docs.cloud.google.com/chronicle/docs/administration/feed-management)

## Locate the missing stage

Trace source availability → collection → raw ingestion → parsing and normalization → UDM search. Record event time, source publication time if known, collection time, and ingestion time separately. Source-side batching and platform processing can both delay visibility. Check source permissions, filtering, rate limits, collector health, feed errors, and the active log type before changing anything. [Data availability](https://docs.cloud.google.com/chronicle/docs/investigation/expected-data-availability-for-search)

If raw data exists but UDM does not, inspect parser health and representative errors with [Parse logs](../parsing-google-secops-logs/SKILL.md). Also check search scope, access restrictions, and processing state with [Search](../searching-google-secops/SKILL.md); an empty query alone does not prove a parser defect. A recent ingestion can contain old event timestamps, so use a bounded search covering the event time. [Search time ranges](https://docs.cloud.google.com/chronicle/docs/investigation/udm-search-best-practices)

For example, a feed receives synthetic `sample-17` at 10:04 UTC, but its event timestamp is 08:46 UTC. A 10:00–10:10 UDM search cannot establish that the record is missing. Search around 08:46 using stable values observed in that record, and inspect its raw-to-UDM association. Report the last confirmed stage and the next unresolved check. Do not retry ingestion or reset a collection cursor merely because the query returned zero rows.

Return the scoped configuration or diagnosis, representative record identifiers, observed timestamps, and evidence for each confirmed stage. Keep captures and credentials outside the skill pack. Without tenant access, label the configuration and verification steps as proposed.
