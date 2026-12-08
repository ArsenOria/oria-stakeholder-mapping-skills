---
name: stakeholder-engagement-brief
description: Prepare a source-linked stakeholder engagement review or slide brief from a supplied power–interest assessment, including open evidence questions.
---

# Stakeholder engagement brief

Use the caller's supplied stakeholder assessment JSON. If it is missing, ask for a file in the documented format.

1. Read [assessment rules](references/assessments.md) if needed. Let the script read the supplied file.
2. Run `python3 -B "<absolute path to this skill>/scripts/build_brief.py" "<input JSON file>"` in Bash. Use the actual path of this installed skill. The command should contain only this Python invocation.
3. Return the Markdown output. If validation fails, relay the error and ask the caller to correct the identified row or field.

Treat the engagement steps as proposals for review. Keep unknown axes visible and retain the supplied evidence for slide notes.
