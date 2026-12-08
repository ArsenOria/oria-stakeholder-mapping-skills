# Repository guidance

- `skills/` contains two portable Claude skills. Preserve the Python 3.9 standard-library interfaces. Keep the two bundled copies of `stakeholders.py` identical so either skill can run independently.
- `examples/` contains synthetic role-level assessments, exact Markdown outputs and live Claude Code answers.
- Run `python3 -B -m unittest discover -s tests` and `python3 -B .github/scripts/validate_repo.py` from the repository root.
- Update the generated README, manifests, community files and previews through the build-citable-repo skill. Edit the source layout, community data and preview scene. Preserve raw live output as recorded.
- Use synthetic role and group data in public examples. Describe the separately installed Oria connector and add-in alongside the local workflow.
