---
name: developing-google-secops-integrations
description: Build or debug Google SecOps SOAR custom integrations, Python actions, managers, and scheduled jobs. Use for SDK parameters, result contracts, asynchronous execution, dependencies, and integration tests; use connector troubleshooting for alert ingestion state.
---

# Develop a Google SecOps SOAR integration

Identify the integration, component type, installed version, supported Python runtime, execution location, and external API contract. Inspect an existing component or the platform-generated template before writing code. Use the repository's existing development workflow; Google documents local development with Content Hub tooling as well as the built-in IDE. Read the current tooling instructions before generating commands or packaging metadata. [Build custom integrations](https://docs.cloud.google.com/chronicle/docs/soar/respond/ide/building-a-custom-integration)

## Preserve the action contract

Keep external API access in the existing Manager where one is present. Validate input types, bound request timeouts and pagination, keep TLS verification enabled, and expose actionable errors without credentials or raw sensitive responses. Read credentials from the configured integration instance or secret store, preserving the case environment and intended instance; do not hardcode a production default.

For a Python action, use the installed SDK's `SiemplifyAction` template and its parameter extraction methods. Match configured parameter names and types exactly. Restrict processing to the requested, supported entities. Publish structured output through `siemplify.result.add_result_json(...)` or entity results as appropriate, and finish through `siemplify.end(message, result_value, execution_state)`. The Script Result returned by `end` and a JSON result are different outputs; downstream conditions must use the right one. Code after `end` does not run. [Custom actions](https://docs.cloud.google.com/chronicle/docs/soar/respond/ide/creating-a-custom-action) · [SDK termination contract](https://docs.cloud.google.com/chronicle/docs/soar/reference/siemplify-module)

Define successful empty results, partial entity failures, API errors, and timeouts explicitly. Use the SDK's named execution-state constants from the installed template. Do not report a successful action merely because its HTTP request was accepted, and do not conflate an empty lookup with failed authentication. Preserve the existing output schema or update all consuming playbook conditions when changing it. The action `end` requirement is not a blanket rule for scheduled jobs or connectors; use their own component contracts.

For async actions, separate initial submission from subsequent polling. Persist the external operation ID using the template's supported continuation mechanism, return an in-progress state while unfinished, and finish only on a terminal result. Bound both individual requests and total action duration; do not resubmit a job on every poll. Check step-level overrides when IDE timeout changes appear ineffective. [Async timeout settings](https://docs.cloud.google.com/chronicle/docs/soar/respond/working-with-playbooks/how-do-i-configure-timeouts-for-playbook-async-actions)

## Check compatibility and behavior

Test the smallest meaningful contract with mocked vendor responses: a valid result, an empty result, invalid input, 401/403, throttling, timeout, malformed JSON, and partial entity failures as applicable. For async work, exercise initial submission, repeated polling, completion, and expiry. Assert the public outputs and absence of duplicate external writes. Use the tenant's supported SDK/runtime for integration validation; a local Python test does not establish platform execution.

Before a live edit, preserve the current component, dependencies, parameters, and relevant consumers. Distinguish a local patch, imported integration, successful action run, and verified external effect. Running a test action may call a real external product; use mock responses or an authorized test instance. Follow [playbook testing](../building-google-secops-playbooks/SKILL.md) when validating action outputs in a workflow.

For SOAR API migration, standard built-in SDK methods generally need no code rewrite. Manually assembled requests using legacy platform URLs or keys require separate review against the tenant's current migration guidance; do not globally replace SDK calls or assume external-client migration steps also apply to code running inside SOAR. If the current guidance says internal custom-code migration support is pending, leave those internal calls unchanged until the supported instructions are published. Use [the API skill](../using-google-secops-api/SKILL.md) for that boundary. [SOAR API migration](https://docs.cloud.google.com/chronicle/docs/soar/admin-tasks/advanced/api-migration-guide)
