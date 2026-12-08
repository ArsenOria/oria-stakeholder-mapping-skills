# Role-level stakeholder assessments

Use a UTF-8 JSON object with a decision, an assessment date in `YYYY-MM-DD` form, and a nonempty stakeholder array. Use unique identifiers of 1–40 ASCII letters, digits, hyphens or underscores, starting with a letter or digit. Use role or group labels and keep the actual sources in your own records.

```json
{
  "decision": "Expand the dispatch pilot",
  "as_of": "2026-12-08",
  "stakeholders": [
    {
      "id": "OPS",
      "role": "Operations lead",
      "power": {"level": "high", "rationale": "Signs off on the pilot", "source": "NOTE-01"},
      "interest": {"level": "unknown", "rationale": "Review participation is unconfirmed"}
    }
  ]
}
```

Include both axis keys. An axis can be `null` or an object whose `level` is `high`, `low` or `unknown`. Use a source ID and single-line rationale to support each high or low result. The tool leaves a row unplaced when either axis is unknown or lacks rationale or a source ID, while retaining the details provided. An explicit unknown can carry a rationale and a source.

Power describes the ability to affect this decision. Interest describes involvement or concern about this specific decision. The tool uses these written contact levels from the UK Government Analysis Function’s [power–interest guidance, under “How power and interest are used together”](https://analysisfunction.civilservice.gov.uk/policy-store/stakeholder-mapping/).

| Power | Interest | Contact level |
| --- | --- | --- |
| High | High | Manage closely |
| High | Low | Keep satisfied |
| Low | High | Consult with |
| Low | Low | Keep informed |

Use the output as a dated snapshot based on the assessments supplied. Check source content and update the map as project responsibilities or interest change.

The brief uses the quadrant to suggest a step for review. Unplaced roles receive an evidence question instead. The proposed steps are subject to project review.
