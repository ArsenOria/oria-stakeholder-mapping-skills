"""Read and classify supplied role-level stakeholder assessments."""

import argparse
from dataclasses import dataclass
from datetime import date
import html
import json
from pathlib import Path
import re
from typing import Optional, Tuple


IDENTIFIER = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,39}")
ISO_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
MARKDOWN_PUNCTUATION = re.compile(r"([\\`*_{}\[\]()!#+.\-|~])")
QUADRANTS = {
    ("high", "high"): "Manage closely",
    ("high", "low"): "Keep satisfied",
    ("low", "high"): "Consult with",
    ("low", "low"): "Keep informed",
}


@dataclass(frozen=True)
class Assessment:
    level: str
    rationale: Optional[str] = None
    source: Optional[str] = None

    @property
    def confirmed(self):
        return self.level != "unknown" and bool(self.rationale and self.source)

    def gap(self):
        if self.level == "unknown":
            return "level unknown"
        missing = [label for label, value in (("rationale", self.rationale), ("source", self.source)) if not value]
        return "missing " + " and ".join(missing) if missing else None


@dataclass(frozen=True)
class Stakeholder:
    id: str
    role: str
    power: Assessment
    interest: Assessment

    @property
    def quadrant(self):
        if self.power.confirmed and self.interest.confirmed:
            return QUADRANTS[(self.power.level, self.interest.level)]
        return "Unplaced"

    def gaps(self):
        return [(name, axis.gap()) for name, axis in self.axes() if not axis.confirmed]

    def axes(self):
        return (("Power", self.power), ("Interest", self.interest))


@dataclass(frozen=True)
class Mapping:
    decision: str
    as_of: date
    stakeholders: Tuple[Stakeholder, ...]


def literal(value):
    """Keep Markdown syntax from changing the meaning of supplied text."""
    return MARKDOWN_PUNCTUATION.sub(r"\\\1", html.escape(value, quote=False))


def object_fields(value, label, required, optional=()):
    if not isinstance(value, dict):
        raise ValueError(f"{label} must be an object")
    missing = set(required) - value.keys()
    if missing:
        raise ValueError(f"{label} is missing: {', '.join(sorted(missing))}")
    if value.keys() - set(required) - set(optional):
        raise ValueError(f"{label} contains unknown fields")
    return value


def clean_text(value, label):
    if not isinstance(value, str) or not value.isprintable() or not value.strip():
        raise ValueError(f"{label} must be nonempty, printable, single-line text")
    return value.strip()


def identifier(value, label):
    if not isinstance(value, str) or not IDENTIFIER.fullmatch(value):
        raise ValueError(f"{label} must use 1–40 ASCII letters, digits, hyphens or underscores")
    return value


def read_date(value):
    if isinstance(value, str) and ISO_DATE.fullmatch(value):
        try:
            return date.fromisoformat(value)
        except ValueError:
            pass
    raise ValueError("as_of must be a valid YYYY-MM-DD date")


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("input contains a duplicate JSON key")
        result[key] = value
    return result


def nonstandard_constant(_):
    raise ValueError("input contains a nonfinite number")


def read_json(path):
    try:
        raw = Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        raise ValueError("input must be a readable UTF-8 file") from None
    try:
        return json.loads(raw, object_pairs_hook=unique_keys, parse_constant=nonstandard_constant)
    except json.JSONDecodeError as error:
        raise ValueError(f"invalid JSON at line {error.lineno}, column {error.colno}") from None
    except RecursionError:
        raise ValueError("input JSON is nested too deeply") from None


def read_axis(value, label):
    if value is None:
        return Assessment("unknown")
    row = object_fields(value, label, ("level",), ("rationale", "source"))
    level = row["level"]
    if level not in ("high", "low", "unknown"):
        raise ValueError(f"{label} level must be high, low or unknown")
    rationale = row.get("rationale")
    source = row.get("source")
    return Assessment(
        level,
        clean_text(rationale, f"{label} rationale") if rationale is not None else None,
        identifier(source, f"{label} source") if source is not None else None,
    )


def read_mapping(path):
    root = object_fields(read_json(path), "mapping", ("decision", "as_of", "stakeholders"))
    decision = clean_text(root["decision"], "decision")
    as_of = read_date(root["as_of"])
    rows = root["stakeholders"]
    if not isinstance(rows, list) or not rows:
        raise ValueError("stakeholders must be a nonempty array")
    result = {}
    for position, item in enumerate(rows, start=1):
        field = f"stakeholder row {position}"
        row = object_fields(item, field, ("id", "role", "power", "interest"))
        key = identifier(row["id"], f"{field} id")
        if key in result:
            raise ValueError(f"{field} repeats a stakeholder ID")
        result[key] = Stakeholder(
            key,
            clean_text(row["role"], f"{field} role"),
            read_axis(row["power"], f"{field} power"),
            read_axis(row["interest"], f"{field} interest"),
        )
    return Mapping(decision, as_of, tuple(result.values()))


def axis_summary(axis):
    if axis.confirmed:
        return axis.level.capitalize()
    if axis.level == "unknown":
        return "Unknown"
    return f"{axis.level.capitalize()} (unconfirmed)"


def evidence_summary(axis):
    rationale = literal(axis.rationale) if axis.rationale else "Rationale unavailable"
    source = f"source `{axis.source}`" if axis.source else "source unavailable"
    return f"{rationale} ({source})"


def table(headers, rows):
    return [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
        *("| " + " | ".join(row) + " |" for row in rows),
    ]


def command(description, render):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("input", help="Path to the supplied stakeholder JSON")
    args = parser.parse_args()
    try:
        mapping = read_mapping(args.input)
    except ValueError as error:
        parser.exit(2, f"Error: {error}\n")
    print(render(mapping))
