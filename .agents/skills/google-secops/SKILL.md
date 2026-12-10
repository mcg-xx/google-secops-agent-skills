---
name: google-secops
description: Select a Google SecOps skill when asked what this pack covers, which workflow fits, or how to trace a problem across SIEM ingestion, detection, investigation and SOAR response.
---

# Choose a Google SecOps skill

This pack provides workflow instructions and synthetic evaluations. It does not install a live connector, supply credentials or grant tenant access.

Identify the observable result the user needs and the last confirmed stage. Google Security Operations includes SIEM, SOAR and a unified experience; use the tenant's available features and migration state. Chronicle API names and Siemplify SDK class names can still be correct. [Product overview](https://docs.cloud.google.com/chronicle/docs/secops/secops-overview)

| If the user needs to… | Load |
| --- | --- |
| Onboard telemetry, configure a feed or collector, or find a missing raw log | [Ingest logs](../ingesting-google-secops-logs/SKILL.md) |
| Map raw fields to UDM, fix normalization or choose a parser extension | [Parse logs](../parsing-google-secops-logs/SKILL.md) |
| Write a bounded UDM search, aggregate events or explain empty results | [Search telemetry](../searching-google-secops/SKILL.md) |
| Author or tune a YARA-L 2.0 rule, test it, or manage detection deployment | [Write detections](../writing-google-secops-detections/SKILL.md) |
| Investigate a SIEM alert, pivot through events or scope affected entities | [Investigate alerts](../investigating-google-secops-alerts/SKILL.md) |
| Triage a SOAR case and its alerts/entities or update case disposition | [Triage cases](../triaging-google-secops-cases/SKILL.md) |
| Build, debug or test playbook triggers, branches and action sequences | [Build playbooks](../building-google-secops-playbooks/SKILL.md) |
| Implement a Python integration action or fix its SDK result contract | [Develop integrations](../developing-google-secops-integrations/SKILL.md) |
| Diagnose SOAR connector polling, checkpoints, duplicate or missing alerts | [Troubleshoot connectors](../troubleshooting-google-secops-connectors/SKILL.md) |
| Select an API surface, authenticate, scope a request or migrate a legacy call | [Use APIs](../using-google-secops-api/SKILL.md) |

For a selection question, name the workflow and the clue that selects it. For a concrete task, follow its specialist skill directly. A SIEM feed collects telemetry for normalization and search; a SOAR connector ingests alerts for case workflows. Parsing uses parser mappings; YARA-L belongs to downstream search and detection. A request to author a detection is different from investigating one that already fired.

## Trace a SIEM-to-SOAR handoff

For “the rule test found the event, but there is no case,” start with the detection workflow. A test match does not establish an active rule deployment, live detection or generated alert. Check the rule revision, live/alerting state, event-time window and actual detection/alert IDs. Preserve the tenant, source event ID, event timestamp, receipt time and rule revision across the handoff.

If an alert exists, trace the tenant's actual SIEM-to-SOAR path. Use connector troubleshooting when that path uses a connector; inspect the native handoff when it does not. Look for its stable external alert ID, ingestion/filter errors and destination environment. Use case triage to inspect grouping and existing cases before assuming every alert must create a new case. If the case contains the alert but no playbook runs, check the playbook's attachment, trigger, activation and execution history.

For example, a test matched event `lab-login-17` at `2026-11-18T08:03:00Z`, but the supplied live deployment is disabled and there is no live alert ID. The last confirmed result is a test match; investigate deployment state before connector delivery. Do not enable the rule or run a response action during read-only diagnosis.

Carry evidence between workflows without upgrading its meaning: raw receipt, searchable UDM, test match, live alert, case membership, action completion and external effect are separate observations. For work outside this catalog, use the relevant [Google SecOps documentation](https://docs.cloud.google.com/chronicle/docs) and state the coverage limit.
