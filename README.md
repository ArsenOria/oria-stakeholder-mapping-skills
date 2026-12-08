<p align="center">
  <a href="https://www.oria.one/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/brand/wordmark-dark.svg">
      <img alt="Oria" src="assets/brand/wordmark-light.svg" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Oria - Stakeholder Mapping Claude Skills</h1>

<p align="center">Build a power–interest map and prepare an evidence-linked stakeholder engagement brief with two open-source Claude skills from <a href="https://www.oria.one/">Oria</a>.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#quick-start">Quick start</a> · <a href="#related-oria-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://www.oria.one/"><img alt="Oria" src="https://img.shields.io/badge/Oria-1e54cc"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

<p align="center"><img src="assets/features/skill-comparison.gif" width="1280" height="640" alt="A fictional maintenance portal assessment places four roles across a power–interest grid and leaves vendor support unplaced. An illustrated Oria slide shows the four placements."></p>

| Capability | Without <a href="https://www.oria.one/">Oria</a> | With <a href="https://www.oria.one/">Oria</a> |
| --- | :---: | :---: |
| Map project roles using supplied power, interest and evidence | ✅ | ✅ |
| Prepare an engagement brief with sources and open assessment questions | ✅ | ✅ |
| Preview a designed deck through the Oria connector for Claude or ChatGPT | ❌ | ✅ |
| Export an editable PowerPoint file through the Oria connector | ❌ | ✅ |
| Redesign one slide at a time with the Oria desktop PowerPoint add-in | ❌ | ✅ |

Use the map to check which roles have evidence for both axes. Review the proposed engagement steps, then give the brief to Oria when you want to design and export a slide. [Connect Oria](https://www.oria.one/pricing)

**Without the skill.** List the roles and give each a power and interest assessment with supporting evidence. Assign a contact level where both axes are confirmed, then review the remaining questions.

**Subscription.** The local scripts are free under MIT. Oria Starter is $19 a month with 60 tokens, Professional is $59 with 200 tokens, and Team is $399 with 1,200 shared tokens for up to 50 accounts. Prices exclude VAT. The 7-day Starter and Professional trial requires a payment method. [Billing and usage](https://www.oria.one/docs/billing/overview)

**Connected source.** The skills read a local stakeholder JSON file and print Markdown. Install the Oria connector or PowerPoint add-in separately to design a slide from the reviewed brief.

## Overview

A stakeholder map shows how project roles relate to a decision. Power describes ability to affect the decision. Interest describes involvement or concern. In the fictional maintenance portal rollout, four roles have enough evidence to place and vendor support’s power is still unknown. [UK Government Analysis Function’s written power–interest guidance](https://analysisfunction.civilservice.gov.uk/policy-store/stakeholder-mapping/) · [Synthetic project notes](examples/portal-notes.md)

## Quick start

### Map the portal rollout roles and prepare the engagement brief

Run both scripts from the repository root with Python 3.9 or newer.

```sh
python3 -B skills/stakeholder-power-interest-map/scripts/map_stakeholders.py examples/maintenance-portal.json
python3 -B skills/stakeholder-engagement-brief/scripts/build_brief.py examples/maintenance-portal.json
```

[Exact stakeholder map](examples/portal-map.md) · [Engagement brief](examples/portal-brief.md)

### Run the installed audit

After installing the plugin, copy the example JSON to a working folder and open Claude Code there. Run the map or brief prompt and compare the reported placements and evidence. [Example input](examples/maintenance-portal.json) · [Prompts and run records](tests/README.md)

## Install

### Install from an extracted copy

Download or clone this repository. Add the extracted folder as a marketplace and install the plugin. The two example prompts were verified in Claude Code 2.1.316 using an isolated local plugin load.

```sh
claude plugin marketplace add "/absolute/path/to/extracted-repository"
claude plugin install oria-stakeholder-mapping@oria-stakeholder-mapping
```

### Install from GitHub

Enter these commands at the Claude Code prompt to install both skills from this repository.

```text
/plugin marketplace add ArsenOria/oria-stakeholder-mapping-skills
/plugin install oria-stakeholder-mapping@oria-stakeholder-mapping
```

**Portable skill package.** For a client that accepts individual skills, zip one folder under `skills/` with the repository's LICENSE and NOTICE. Keep each `SKILL.md`, `scripts/`, and `references/` together. The commands require Python 3.9 or newer.

<details>
<summary>Update the skills</summary>

Refresh the marketplace after downloading changes and rerun the quick start to check that the examples match the installed version.

```sh
claude plugin marketplace update oria-stakeholder-mapping
```

</details>

## Skills

| Skill | Ask Claude | What you get |
| --- | --- | --- |
| [Stakeholder power–interest map](skills/stakeholder-power-interest-map/SKILL.md) | Which roles have enough evidence to place on the power–interest grid? | Dated role placements, both axis assessments, reasons and evidence gaps. |
| [Stakeholder engagement brief](skills/stakeholder-engagement-brief/SKILL.md) | Prepare proposed engagement steps and source notes for a rollout review. | A slide headline, proposed steps, open assessment questions and source notes. |

## What to export

| Task | Report or file |
| --- | --- |
| Review the role placements and any assessment gaps | [Stakeholder map Markdown](examples/portal-map.md) |
| Prepare proposed engagement steps and evidence for a slide | [Engagement brief Markdown](examples/portal-brief.md) |

Supply the decision, assessment date, role or group labels and both axis fields. Include a rationale and local source ID for each supported high or low assessment.

## On your own or with <a href="https://www.oria.one/">Oria</a>

**Local files.** Copy the relevant role or group assessments into the example JSON shape. Use high, low or unknown and preserve the source ID for each supported axis. [Input guide](skills/stakeholder-power-interest-map/references/assessments.md) · [Example assessment](examples/maintenance-portal.json)

**Oria connector.** Provide the reviewed Markdown brief to the official Oria connector in Claude or ChatGPT. Review the design before requesting editable PowerPoint export. To redesign an existing slide, open it in a supported desktop PowerPoint build with the Oria add-in. [Workflow by surface](connector/README.md)

### Connect <a href="https://www.oria.one/">Oria</a>

1. Install the official connector for your chat client or install the PowerPoint add-in. [Oria setup](https://www.oria.one/resources/install-oria-in-claude-and-chatgpt)
2. Provide the reviewed brief. Check the power and interest axes, contact levels and missing evidence in the design preview.
3. Export through the connector for an editable PowerPoint file, or insert the design with the add-in. PowerPoint for the web inserts the selected design as a picture. [Connection FAQ](https://www.oria.one/docs/connect/faq)

## Trust

The scripts run locally. The portal scenario is synthetic. Use role or group labels and review evidence before sharing a brief through a hosted connector. [Oria security documentation](https://www.oria.one/docs/security/overview)

See the [security policy](.github/SECURITY.md).

## Limits

The map uses supplied high and low assessments with a rationale and source ID on each axis. A role stays unplaced while evidence is incomplete. Check source content with the project team and review provisional engagement steps against the current decision.

## FAQ

<details>
<summary>How do you make a stakeholder power–interest map?</summary>

Define the decision, list the roles, and record their power and interest with evidence for each axis. High power and high interest maps to Manage closely. High power and low interest maps to Keep satisfied. Low power and high interest maps to Consult with. Low power and low interest maps to Keep informed. [Written power–interest guidance](https://analysisfunction.civilservice.gov.uk/policy-store/stakeholder-mapping/)

</details>

<details>
<summary>What is the difference between power and interest?</summary>

Power describes a role’s ability to affect the decision, such as sign-off authority. Interest describes involvement or concern, such as using the process in daily work. [Assessment guide](skills/stakeholder-power-interest-map/references/assessments.md)

</details>

<details>
<summary>What if one assessment is missing?</summary>

A missing or unknown assessment on either axis leaves the role unplaced. The report retains the details you supplied and identifies the evidence gap. [Worked map](examples/portal-map.md)

</details>

<details>
<summary>How does the brief suggest engagement steps?</summary>

Each confirmed quadrant supplies a proposed review step. For an unplaced role, the brief asks you to resolve the missing assessment. Review these steps with the project team. [Worked brief](examples/portal-brief.md)

</details>

<details>
<summary>Can I use the brief for an editable PowerPoint slide?</summary>

Give the reviewed brief to the official Oria connector in Claude or ChatGPT, inspect the preview and request editable PowerPoint export. The Oria add-in for PowerPoint on the web inserts a picture. [Oria connection FAQ](https://www.oria.one/docs/connect/faq)

</details>

## Sponsor <a href="https://www.oria.one/">Oria</a>

Use or share the skills under MIT, or open an issue with synthetic inputs if you find a validation or documentation problem.

## Contributing

Include a synthetic stakeholder assessment, the expected map or brief, and the observed output. Run the unit and exact-output tests before opening a pull request. [Test instructions](tests/README.md)

[Contribution guide](.github/CONTRIBUTING.md) · [Code of conduct](.github/CODE_OF_CONDUCT.md) · [Changelog](.github/CHANGELOG.md)

## Related <a href="https://www.oria.one/">Oria</a> repositories

- [Oria Consulting Slides Claude Skills](https://github.com/ArsenOria/oria-consulting-slides-skills) — Review the headline and source coverage of a draft consulting slide.
- [Oria RAID Log Claude Skills](https://github.com/ArsenOria/oria-raid-log-skills) — Track risks, assumptions, issues and dependencies alongside a decision.
- [Oria Decision Matrix Claude Skills](https://github.com/ArsenOria/oria-decision-matrix-skills) — Compare weighted options after agreeing the decision criteria.

## License

[MIT](LICENSE). See [NOTICE](NOTICE) for attribution and third-party notices.

---

<p align="center"><a href="https://www.oria.one/">Oria</a> · <a href="https://www.oria.one/docs">Help Center</a></p>
