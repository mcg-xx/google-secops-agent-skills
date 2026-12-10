---
name: troubleshooting-google-secops-connectors
description: Configure or diagnose Google SecOps SOAR connector alert ingestion, missing or duplicate cases, environment mapping, polling checkpoints, and connector execution failures. Use for SOAR alert intake, not SIEM log feeds or UDM parsers.
---

# Diagnose Google SecOps SOAR connector ingestion

Identify the instance, connector and integration versions, connector instance, execution host or remote agent, destination environment, incident window, and one source alert ID. A SOAR connector pulls alerts/events into the case-processing path; it is not the same resource as a SIEM log feed. Use [SIEM ingestion](../ingesting-google-secops-logs/SKILL.md) for missing telemetry in UDM Search. [Connector overview](https://docs.cloud.google.com/chronicle/docs/soar/ingest/connectors/ingest-your-data-connectors)

## Find the last confirmed stage

1. Confirm the source alert exists within the connector's effective lookback and source filter. Distinguish alert creation/update time from ingestion time and record timestamp units and time zone. Inspect API permissions, pagination, rate limits, and source retention if a direct source lookup succeeds but polling misses it.
2. Check connector activation, schedule, last run, integration-instance selection, and execution location. A Ping result tests only its own connectivity/credentials; it does not establish a successful connector cycle. On a remote agent, inspect its connectivity and run logs before changing code or credentials.
3. Read the relevant connector logs and record fetched, filtered, duplicate, overflowed, returned, and failed counts where available. Temporarily enable scoped log collection only as needed and keep credentials and payloads out of shared output. [Connector logs](https://docs.cloud.google.com/chronicle/docs/soar/ingest/connectors/view-connector-logs)
4. Trace the source alert through the returned package, mapping/modeling, grouping, and SOAR environment to its case/alert IDs. Inspect existing cases as well as new ones: grouping can attach an alert to a previous case. A connector returning an alert is not yet proof that the expected analyst can see it.

## Diagnose environment and state errors

Inspect the configured static environment, extracted environment field, aliases, and fallback rules. A nonempty unregistered environment can receive alerts and run playbooks while its cases remain unavailable in the UI until the environment is registered. Do not infer dropped data from the default queue alone, or automatically replay those alerts. Correcting a mapping, creating an environment, and replaying history are separate changes. [Environment mapping](https://docs.cloud.google.com/chronicle/docs/soar/ingest/connectors/defining-environments-in-connectors)

For custom code, inspect stable source alert identifiers, saved cursor/timestamp, pagination, tie handling, deduplication, and overflow behavior. Compare the source's timestamp units with the actual SDK/template contract. Preserve state before an authorized edit or replay. Advancing a timestamp to the wall clock while pages remain unread can lose alerts; resetting it can duplicate alerts and trigger automation. Account for records intentionally filtered or overflowed according to the connector's documented behavior rather than endlessly rereading them. [Custom connectors](https://docs.cloud.google.com/chronicle/docs/soar/respond/ide/creating-a-custom-connector)

Use the installed connector template's `AlertInfo`/legacy `CaseInfo` model and return-package contract. Check test-mode behavior before running once: test execution must not consume production checkpoint state, and source APIs may themselves change state, such as marking messages read. Include separate checks for returned test alerts and destination case visibility in the test plan; if delivery is mocked or not authorized, leave case receipt unverified. Use the SDK's context/timestamp functions as supported by the installed version rather than assuming a shared local file or a universal time unit. [Connector SDK](https://docs.cloud.google.com/chronicle/docs/soar/reference/siemplify-connectors-module)

## Verify the requested repair

Make the smallest authorized change after preserving configuration and checkpoint state. Bound any approved catch-up by source IDs or an interval, consider downstream playbook effects, and reconcile expected, returned, and visible alert counts. Verify a known source alert in the correct environment and its destination case, then check the next polling cycle for duplicates or gaps. Report the last confirmed stage and remaining uncertainty when no live execution is available. Use [integration development](../developing-google-secops-integrations/SKILL.md) if the fix requires shared Manager or SDK action code changes.
