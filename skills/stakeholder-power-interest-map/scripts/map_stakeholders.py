"""Build a power–interest map from supplied project assessments."""

from stakeholders import axis_summary, command, evidence_summary, literal, table


def render(mapping):
    stakeholders = mapping.stakeholders
    unplaced = sum(row.quadrant == "Unplaced" for row in stakeholders)
    lines = [
        "# Stakeholder power–interest map",
        "",
        f"Decision: {literal(mapping.decision)}",
        f"Assessment date: {mapping.as_of}",
        f"**{len(stakeholders) - unplaced} mapped · {unplaced} unplaced**",
        "",
    ]
    lines.extend(table(
        ("ID", "Role or group", "Power", "Interest", "Contact level", "Evidence gap"),
        [
            (
                f"`{row.id}`", literal(row.role), axis_summary(row.power),
                axis_summary(row.interest), row.quadrant,
                ", ".join(f"{axis.lower()}: {gap}" for axis, gap in row.gaps()) or "—",
            )
            for row in stakeholders
        ],
    ))
    lines.extend(["", "## Supplied rationale and sources", ""])
    for row in stakeholders:
        lines.append(f"- `{row.id}` **{literal(row.role)}**")
        for axis, assessment in row.axes():
            lines.append(f"  - {axis}: {evidence_summary(assessment)}")
    return "\n".join(lines)


if __name__ == "__main__":
    command(__doc__, render)
