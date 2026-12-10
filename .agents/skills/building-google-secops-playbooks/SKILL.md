---
name: building-google-secops-playbooks
description: Design, debug, test, or activate Google SecOps SOAR playbooks and blocks, including triggers, entity scope, action outputs, conditions, and failure paths. Use for automation flow rather than custom Python action implementation.
---

# Build a Google SecOps SOAR playbook

Define the desired outcome, instance, environments, trigger, target entities, and available integration instances. Inspect the existing playbook and any shared blocks before editing; preserve their configuration and current activation state securely. Check tenant capabilities before using case-scoped playbooks or reaction triggers: these features can vary by rollout. [Playbook overview](https://docs.cloud.google.com/chronicle/docs/soar/respond/working-with-playbooks/whats-on-the-playbooks-screen) · [Attachment and scope](https://docs.cloud.google.com/chronicle/docs/soar/respond/working-with-playbooks/attach-playbooks-to-alerts-cases)

## Specify the workflow

- Match the trigger to the real incoming fields. An Alert Type trigger uses the alert's **Rule Generator**, not its display title. Check environment scope, activation, competing playbook priority, and attachment evidence when a playbook does not start. Do not use an unrestricted trigger to conceal a mismatched field. [Alert Type triggers](https://docs.cloud.google.com/chronicle/docs/soar/respond/working-with-playbooks/using-alert-type-trigger-in-a-playbook)
- For each action, state its integration instance, input placeholders, entity selection, output contract, and whether it is automatic or manual. Inspect the installed action's documented Script Result and JSON schema before writing a condition; a missing field or failed lookup must not silently become a clean verdict.
- Separate successful enrichment with no matches from execution failure, partial results, and timeout. Define failure branches and whether later steps may proceed. For asynchronous actions, inspect both the action definition and the playbook step's saved polling and timeout settings. [Async timeouts](https://docs.cloud.google.com/chronicle/docs/soar/respond/working-with-playbooks/how-do-i-configure-timeouts-for-playbook-async-actions)
- Keep containment and outbound communications within the requested authorization. Where a workflow calls for analyst approval, use a manual action or appropriate approval step before the effect. Design repeat execution around stable alert/entity or external operation IDs so retrying does not duplicate tickets or containment requests.

Use the installed integration's action names and parameters. If a necessary action is absent, identify the gap and use [integration development](../developing-google-secops-integrations/SKILL.md); do not invent an executable playbook export format.

## Test without confusing simulation and execution

Use an inactive copy and synthetic test case when changing logic. **The Playbook Simulator runs actions live by default.** A test case isolates internal test entities, not the connected products. Before the first run, enable step-level **Simulate mode** with the required Script Result and suitable JSON outputs for steps whose effects are outside the authorized test. Built-in SOAR actions do not support this mode; omit those steps from a no-write test or use an explicitly authorized test scope. Pinning results occurs after execution and does not protect the first run. [Simulator behavior](https://docs.cloud.google.com/chronicle/docs/soar/respond/working-with-playbooks/working-with-playbook-simulator)

Exercise matching and nonmatching triggers, each condition branch, absent entities, empty enrichment, failures, timeouts, and a repeated alert. Record the input, expected branch, actual branch, and whether each result was mocked or came from a live action. A simulated containment result validates the branch, not host isolation.

Do not save simulation changes into an active production playbook or shared block without accounting for its consumers. Turning the simulator off returns steps to live execution; inspect the saved configuration and activation scope before an authorized rollout. Verify attachment and execution on a bounded alert and, for external effects, inspect the target product. Report separately what was drafted, tested, saved, activated, and observed. A request to design or test does not by itself authorize activation.
