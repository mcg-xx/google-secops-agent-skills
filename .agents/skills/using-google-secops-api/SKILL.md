---
name: using-google-secops-api
description: Construct or diagnose Google SecOps SIEM and SOAR API requests involving regional endpoints, authentication, permissions, resource scope, legacy migration or safe updates to an existing object.
---

# Use Google SecOps APIs

Identify the operation, tenant migration state, available API method/version, Google Cloud project ID or number, location and instance ID. For SOAR, also identify the environment and identity's platform access. Use an observed resource name when available; the project display name and SOAR environment name are not substitutes for the instance ID. Choose the supported regional endpoint from the [Chronicle API reference](https://docs.cloud.google.com/chronicle/docs/reference/rest).

## Select the surface and identity

| Surface | Authentication and scope |
| --- | --- |
| Chronicle API for SIEM and migrated SOAR | Regional service endpoint and `projects/{project}/locations/{location}/instances/{instance}` resource names. Use OAuth bearer credentials from the configured Google Cloud identity, and the method's documented IAM permission. Prefer `v1` where the required method exists; verify beta/alpha methods individually. |
| Legacy SIEM API | Identify the existing API family and use the documented method mapping; do not convert a Backstory URL by string substitution. Request/response shapes and permissions can change. |
| Legacy SOAR API | Only for a tenant still using the supported legacy surface: obtain the instance's documented API base and Swagger definition; authenticate with its `AppKey` header. An AppKey is not a Chronicle API bearer token. Check the current migration schedule before choosing this path. |

Use the [authentication guide](https://docs.cloud.google.com/chronicle/docs/reference/authentication), [SIEM API migration mapping](https://docs.cloud.google.com/chronicle/docs/administration/migrate-from-legacy-api-to-chronicle-api), and [legacy SOAR API reference](https://docs.cloud.google.com/chronicle/docs/soar/reference/working-with-chronicle-soar-apis) for the applicable surface. General Chronicle API requests use OAuth; ingestion-specific authentication exceptions do not apply to rule or case APIs.

Prefer Application Default Credentials (ADC), attached workload identity or service-account impersonation. ADC and the gcloud CLI's active identity are separate configurations. The root `.env.example` contains optional client inputs, not an automatic loader. Keep credential files outside this pack and suppress tokens, headers and credential responses in logs. [ADC lookup](https://docs.cloud.google.com/docs/authentication/application-default-credentials)

For migrated SOAR, verify service-account or workload-identity **Group Mapping**, including permission group, SOC role and environments. IAM alone can leave a request unauthenticated or unable to access the intended cases. Inspect the error, endpoint, principal and mappings before broadening permissions. Built-in SDK methods do not require wholesale rewriting. External HTTP clients can follow the migration guide; for manual HTTP calls inside SOAR custom Python, first check whether the documented internal-code migration support and instructions are available. Do not apply an external-client recipe to internal `siemplify.API_ROOT` or `siemplify.api_key` calls ahead of that support. [SOAR API migration](https://docs.cloud.google.com/chronicle/docs/soar/admin-tasks/advanced/api-migration-guide)

## Draft or execute a bounded read

For a confirmed `us` instance, these are read-only request templates. Substitute the observed project and instance; change both hostname and location for another supported region. Resolve the token at runtime without printing it.

```http
GET https://us-chronicle.googleapis.com/v1/projects/{project}/locations/us/instances/{instance}/rules?pageSize=10
Authorization: Bearer <runtime-access-token>
```

The method requires `chronicle.rules.list`. Follow `nextPageToken` with the same scope and filters if a complete inventory is requested; one page is only a sample. [List rules](https://docs.cloud.google.com/chronicle/docs/reference/rest/v1/projects.locations.instances.rules/list)

```http
GET https://us-chronicle.googleapis.com/v1/projects/{project}/locations/us/instances/{instance}/cases?pageSize=10
Authorization: Bearer <runtime-access-token>
```

The documented permission for this method is `chronicle.cases.get`; use the method reference rather than deriving permission names from HTTP verbs. The instance parent has no trailing `/cases` segment; append the collection once. Environment access can limit visible cases. [List cases](https://docs.cloud.google.com/chronicle/docs/reference/rest/v1/projects.locations.instances.cases/list)

Report the API surface/version, redacted request, scope, status and response evidence. For an empty list, check identity visibility and pagination before declaring the tenant empty. If no request was run, label it a draft.

## Update an existing object

Read the exact scoped object and preserve its configuration, revision and any concurrency token securely outside the pack. Check the method's writable fields, update-mask semantics and redacted-secret behavior; do not assume all PATCH methods merge identically. Prepare the smallest authorized change and inspect its diff. Re-read if the target has changed since inspection.

After a write, inspect the response and read the same object back. If it returns an operation, inspect its final outcome before claiming completion. After a timeout, reconcile the operation and current state before retrying; resource creation, case actions and response actions may duplicate effects. A matching read-back can establish saved state without proving how the original request completed. Stop when the authorized saved change is verified; deployment, rule alerting, retrohunts and playbook execution require their own scope.

For runtime verification, hand off to [detections](../writing-google-secops-detections/SKILL.md), [cases](../triaging-google-secops-cases/SKILL.md) or [playbooks](../building-google-secops-playbooks/SKILL.md). A successful API response is not evidence that an external host was isolated or that an alert reached a case.
