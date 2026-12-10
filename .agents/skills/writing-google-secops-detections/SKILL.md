---
name: writing-google-secops-detections
description: Author, test, tune, or deploy Google SecOps YARA-L 2.0 detection rules, including correlation windows, false positives, live status, alerting, and bounded retrohunts. Use for persistent detections rather than ad hoc SIEM searches.
---

# Write Google SecOps detections

Define the behavior to detect, available log types, verified UDM mappings, correlation key, time window, threshold, and expected false positives. Confirm the target instance and whether the request is to draft, test, save, run live, enable alerting, or run a retrohunt. Those states and effects are distinct. Use [Search](../searching-google-secops/SKILL.md) to inspect source records and volume before choosing fields. [Detection rules](https://docs.cloud.google.com/chronicle/docs/detection/default-rules)

## Author and test

Use YARA-L 2.0, not file-scanning YARA or ingestion parser syntax. Keep joins between event variables explicit, scope correlation to an appropriate identity, and inspect default values and repeated fields. Decide whether the threshold counts events or distinct values; event duplication can change an event-count threshold. [Single and multiple event rules](https://docs.cloud.google.com/chronicle/docs/yara-l/yara-l-2-0-examples)

For a synthetic source whose rejected logins are verified as `USER_LOGIN` with `security_result.action = "BLOCK"` and the user in `principal.user.userid`, this draft detects at least five such events for one nonempty user within ten minutes:

```text
rule repeated_blocked_logins {
  meta:
    description = "At least five blocked login events for one user in ten minutes"

  events:
    $e.metadata.event_type = "USER_LOGIN"
    $e.security_result.action = "BLOCK"
    $e.principal.user.userid = $user
    $user != ""

  match:
    $user over 10m

  condition:
    #e >= 5
}
```

`BLOCK` is an explicit assumption for this source, not a universal mapping for authentication failure. Check five matching events inside the window, four events, events split between different users, successful logins, empty users, boundary timestamps, and duplicate records. For richer rules, return relevant entity context in `outcome` using supported fields and functions. Do not claim a rule compiles or produces detections without platform results.

Test a bounded interval containing known positive and negative examples. Inspect the rule revision, test completion or limits, returned detections, and underlying matched events. Test results can differ from live evaluation because historical data and enrichment may have changed. Tune against evidence and explicit exclusions, rather than broadly suppressing suspicious activity. [Rules Editor and test behavior](https://docs.cloud.google.com/chronicle/docs/detection/manage-all-rules)

## Promote only the requested state

For a live change, preserve the current text, revision, live and alerting settings, and relevant dependencies such as reference lists. Re-read before overwriting a changed rule. Save and inspect the resulting revision, then apply only the requested deployment and alerting changes. Live evaluation can produce detections without alerting; an alert is still not proof of case creation or playbook execution. [Live rules](https://docs.cloud.google.com/chronicle/docs/detection/run-rule-live-data)

A retrohunt evaluates historical data for a selected rule version and interval. Run it only within the authorized scope, inspect its final state and results, and report it separately from ongoing live coverage. [Historical rules and retrohunt](https://docs.cloud.google.com/chronicle/docs/detection/run-rule-historical-data)

Return the rule, assumptions, test cases and actual evidence, plus the saved or active revision when applicable. If results regress, restore the previous requested configuration and verify its state; do not automatically enable alerting during recovery.
