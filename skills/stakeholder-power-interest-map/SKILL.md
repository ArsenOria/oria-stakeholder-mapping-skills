---
name: stakeholder-power-interest-map
description: Build a dated stakeholder map or power–interest matrix from supplied role or group assessments and show the evidence gaps that prevent placement.
---

# Stakeholder power–interest map

Use the caller's supplied JSON file. If it is missing, ask for a file in the documented format.

1. Read [assessment rules](references/assessments.md) if needed. Let the script read the supplied file.
2. Run `python3 -B "<absolute path to this skill>/scripts/map_stakeholders.py" "<input JSON file>"` in Bash. Use the actual path of this installed skill. The command should contain only this Python invocation.
3. Return the Markdown output. If validation fails, relay the error and ask the caller to correct the identified row or field.

Keep the supplied role, axis levels and source IDs together. Leave a role unplaced whenever either axis lacks a supported high or low assessment.
