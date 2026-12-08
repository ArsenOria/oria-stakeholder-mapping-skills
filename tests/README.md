# Test the local skills

Use Python 3.9 or newer from the repository root.

```sh
python3 -B -m unittest discover -s tests
python3 -B .github/scripts/validate_repo.py
```

The unit tests cover the four placements, unplaced roles, evidence preservation, literal Markdown, and invalid input. Each skill also ships two exact-output cases for the worked example and missing-axis checks.

| Skill | Live prompt | Expected output | Run record | Trigger prompts |
| --- | --- | --- | --- | --- |
| Stakeholder power–interest map | [Prompt](stakeholder-power-interest-map/prompt.md) | [Expected](stakeholder-power-interest-map/expected.md) | [Recorded run](stakeholder-power-interest-map/runs.md) | [Triggers](stakeholder-power-interest-map/evals/triggers.json) |
| Stakeholder engagement brief | [Prompt](stakeholder-engagement-brief/prompt.md) | [Expected](stakeholder-engagement-brief/expected.md) | [Recorded run](stakeholder-engagement-brief/runs.md) | [Triggers](stakeholder-engagement-brief/evals/triggers.json) |

Copy the [synthetic input](../examples/maintenance-portal.json) to a temporary working folder and run each prompt with Claude Code and `--plugin-dir` pointing to the repository.
