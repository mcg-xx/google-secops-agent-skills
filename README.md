<p align="center">
  <img src="assets/logo.png" alt="Agent Skill logo" width="550" height="550">
</p>

# Google SecOps Agent Skills

A local skill pack for AI agents working with **Google Security Operations SIEM and SOAR**. It covers log ingestion, UDM normalization, search, YARA-L detections, investigation, case triage, playbooks, integration development, connectors and APIs. It contains operating instructions and synthetic evaluations; it does not install a connector or provide a live API client.

Start with a task such as “find why this log never becomes searchable,” “draft a failed-login detection,” or “debug this SOAR playbook without running containment.” The [skill catalog](.agents/skills/google-secops/SKILL.md) selects the workflow and links to official documentation. Google SecOps includes unified and standalone experiences, so each skill checks the target tenant's capabilities. [Google SecOps overview](https://docs.cloud.google.com/chronicle/docs/secops/secops-overview)

## Skill catalog

| Area | Task | Skill |
| --- | --- | --- |
| Routing | Choose a skill or trace a SIEM-to-SOAR workflow | [google-secops](.agents/skills/google-secops/SKILL.md) |
| SIEM | Onboard logs or diagnose ingestion gaps | [ingesting-google-secops-logs](.agents/skills/ingesting-google-secops-logs/SKILL.md) |
| SIEM | Map raw logs to UDM or repair parsing | [parsing-google-secops-logs](.agents/skills/parsing-google-secops-logs/SKILL.md) |
| SIEM | Write and troubleshoot bounded UDM searches | [searching-google-secops](.agents/skills/searching-google-secops/SKILL.md) |
| SIEM | Author, test and manage YARA-L 2.0 detection rules | [writing-google-secops-detections](.agents/skills/writing-google-secops-detections/SKILL.md) |
| SIEM | Investigate detections and scope affected entities | [investigating-google-secops-alerts](.agents/skills/investigating-google-secops-alerts/SKILL.md) |
| SOAR | Triage cases, alerts and entities | [triaging-google-secops-cases](.agents/skills/triaging-google-secops-cases/SKILL.md) |
| SOAR | Design, debug and test playbooks | [building-google-secops-playbooks](.agents/skills/building-google-secops-playbooks/SKILL.md) |
| SOAR | Develop Python integration actions and SDK outputs | [developing-google-secops-integrations](.agents/skills/developing-google-secops-integrations/SKILL.md) |
| SOAR | Diagnose alert ingestion, checkpoints and duplicates | [troubleshooting-google-secops-connectors](.agents/skills/troubleshooting-google-secops-connectors/SKILL.md) |
| API | Resolve authentication, resource scope and API migration | [using-google-secops-api](.agents/skills/using-google-secops-api/SKILL.md) |

## Use the pack

- **Codex** — Open the project root. Skills live in `.agents/skills/`. For another project, copy the required skill directories into that project's `.agents/skills/`, including linked siblings needed for handoffs. Copy the full catalog for complete coverage.
- **Claude Code** — Run `/plugin marketplace add /absolute/path/to/google-secops-agent-skills`, then `/plugin install google-secops@google-secops-agent-skills`. Use `/google-secops:google-secops` for the catalog. The checkout includes the local marketplace and plugin manifests.
- **Other agents** — Point the agent at [AGENTS.md](AGENTS.md) and the applicable `SKILL.md`. `CLAUDE.md` and `GEMINI.md` refer to the shared guide.

The skills use **Google SecOps** as the product name. **Chronicle** remains in Google Cloud API paths and **Siemplify** remains in SOAR SDK classes. These names do not imply that legacy endpoints or authentication apply to every tenant.

## Credentials and live operations

Sample-based work needs no credentials. For live work, use your credential store or copy the [environment template](.env.example):

```sh
cp -n .env.example .env
chmod 600 .env
```

The pack does not load `.env` automatically. Configure your chosen client to consume the values it needs. For Chronicle API, resolve the regional service endpoint, project, location and instance, and use Google Cloud authentication. For SOAR, also check the identity's permission group, role and environment access. Legacy SOAR API keys and older SIEM APIs require a migration-aware workflow; use the [API skill](.agents/skills/using-google-secops-api/SKILL.md) to select the correct surface. [SOAR API migration](https://docs.cloud.google.com/chronicle/docs/soar/admin-tasks/advanced/api-migration-guide)

The [agent guide](AGENTS.md) defines target scoping and evidence reporting. Playbook tests can execute real integration actions. Keep tenant exports, raw logs, credential files and backups outside this repository; keep any local secrets in the ignored `.env` or your credential store. A request to draft or diagnose does not authorize containment or automatic response. [Playbook Simulator behavior](https://docs.cloud.google.com/chronicle/docs/soar/respond/working-with-playbooks/working-with-playbook-simulator)

## Evaluate a change

Run the runner's regression test with Python 3:

```sh
python3 -m unittest discover -s tests -v
```

Use the [eval runner](scripts/run_evals.py) with an agent CLI that reads its prompt from stdin and writes a JSON final response to stdout. For example, with Codex configured locally:

```sh
python3 scripts/run_evals.py --output /tmp/google-secops-before \
  --select using-google-secops-api --select google-secops/case-1 \
  -- codex exec --ephemeral --sandbox read-only --skip-git-repo-check -
```

Omit `--select` to run the full catalog. Each case starts a separate process in a fresh directory containing the agent guides and skills. The runner sends one synthetic request, withholds the rubric, and asks for JSON containing the answer, selected skills, actions taken and evidence. Use an agent configured for offline cases with access to the staged skills and no live tenant tools. A custom CLI wrapper can provide the same stdin/stdout interface.

The new output directory contains a scorecard per skill and case. Review each answer alongside its reported actions and evidence. Set `selection_passed` after checking selection against `should_trigger` and the rubric. Grade each expected check by setting `passed` to `true` or `false`. A successful runner exit means responses were collected in the requested format; it does not mean they passed behavioral review.

To compare a revision, repeat with the same agent settings and a fresh output directory such as `/tmp/google-secops-after`, grade the results, then run `diff -ru /tmp/google-secops-before /tmp/google-secops-after`. These offline cases do not prove that a query compiles, a parser passes platform validation, or a playbook succeeds in a tenant.
