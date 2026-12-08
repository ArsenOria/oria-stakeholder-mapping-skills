"""Build a sourced slide brief and flag open assessment questions."""

from stakeholders import command, evidence_summary, literal, table


SUGGESTIONS = {
    "Manage closely": "Review decision criteria and checkpoints together.",
    "Keep satisfied": "Share a short decision update for review.",
    "Consult with": "Ask for feedback on the proposed change.",
    "Keep informed": "Share a concise progress update when relevant.",
}


def recommended_next_step(row):
    if row.quadrant != "Unplaced":
        return SUGGESTIONS[row.quadrant]
    axes = " and ".join(axis.lower() for axis, _ in row.gaps())
    return f"Confirm {axes} before selecting a contact level."


def render(mapping):
    stakeholders = mapping.stakeholders
    unplaced = sum(row.quadrant == "Unplaced" for row in stakeholders)
    lines = [
        "# Stakeholder engagement brief",
        "",
        f"Decision: {literal(mapping.decision)}",
        f"Assessment date: {mapping.as_of}",
        f"Slide headline: {len(stakeholders) - unplaced} mapped · {unplaced} unplaced",
        "",
        "## Proposed engagement review",
        "",
    ]
    lines.extend(table(
        ("ID", "Role or group", "Contact level", "Suggested review step"),
        [(f"`{row.id}`", literal(row.role), row.quadrant, recommended_next_step(row)) for row in stakeholders],
    ))
    lines.extend(["", "## Evidence and gaps for slide notes", ""])
    for row in stakeholders:
        lines.append(f"- `{row.id}` **{literal(row.role)}**")
        for axis, assessment in row.axes():
            suffix = f" · {assessment.gap()}" if not assessment.confirmed else ""
            lines.append(f"  - {axis}: {evidence_summary(assessment)}{suffix}")
    lines.extend(["", "Review the proposed steps and refresh the assessment when project responsibilities or interest change."])
    return "\n".join(lines)


if __name__ == "__main__":
    command(__doc__, render)
