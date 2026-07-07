"""Build a concise public-signal briefing for Coefficient Giving.

The tool is intentionally lightweight: it turns a CSV of public signals into a
prioritized Markdown or HTML briefing with source links, confidence levels, and
suggested next actions.
"""

from __future__ import annotations

import argparse
import csv
import html
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path


FUND_KEYWORDS = {
    "Navigating Transformative AI": ("ai", "artificial intelligence", "alignment", "governance"),
    "Biosecurity & Pandemic Preparedness": ("biosecurity", "pandemic", "vaccine", "pathogen"),
    "Forecasting": ("forecast", "metaculus", "prediction", "uncertainty"),
    "Global Health & Wellbeing Opportunities": ("global health", "malaria", "vaccination", "chlorination"),
    "Lead Exposure Action Fund": ("lead", "paint", "toxic metal"),
    "Science and Global Health R&D": ("r&d", "research", "trial", "diagnostic", "strep"),
    "Effective Giving & Careers": ("career", "giving", "donor", "talent"),
    "Global Aid Policy": ("aid", "development finance", "multilateral"),
}

SIGNAL_WEIGHTS = {
    "decision": 4,
    "policy": 3,
    "funding": 3,
    "research": 2,
    "operations": 2,
    "media": 1,
}


@dataclass(frozen=True)
class Signal:
    title: str
    source_name: str
    url: str
    published_date: date | None
    summary: str
    fund_tags: tuple[str, ...]
    signal_type: str
    importance: int
    confidence: str
    support: str
    recommended_action: str

    @property
    def priority_score(self) -> int:
        type_weight = SIGNAL_WEIGHTS.get(self.signal_type.lower(), 1)
        return (self.importance * 10) + type_weight


def parse_date(value: str) -> date | None:
    value = value.strip()
    if not value:
        return None
    return datetime.strptime(value, "%Y-%m-%d").date()


def load_signals(path: Path) -> list[Signal]:
    with path.open("r", encoding="utf-8-sig", newline="") as file:
        rows = csv.DictReader(file)
        signals = []
        for row in rows:
            tags = tuple(part.strip() for part in row["fund_tags"].split("|") if part.strip())
            signals.append(
                Signal(
                    title=row["title"].strip(),
                    source_name=row["source_name"].strip(),
                    url=row["url"].strip(),
                    published_date=parse_date(row["published_date"]),
                    summary=row["summary"].strip(),
                    fund_tags=tags,
                    signal_type=row["signal_type"].strip(),
                    importance=int(row["importance"]),
                    confidence=row["confidence"].strip(),
                    support=row["support"].strip(),
                    recommended_action=row["recommended_action"].strip(),
                )
            )
    return signals


def infer_funds(text: str) -> tuple[str, ...]:
    lower_text = text.lower()
    matches = [
        fund
        for fund, keywords in FUND_KEYWORDS.items()
        if any(keyword in lower_text for keyword in keywords)
    ]
    return tuple(matches)


def format_date(value: date | None) -> str:
    return value.isoformat() if value else "undated"


def sort_signals(signals: list[Signal]) -> list[Signal]:
    return sorted(
        signals,
        key=lambda signal: (signal.priority_score, signal.published_date or date.min),
        reverse=True,
    )


def build_markdown(signals: list[Signal], as_of: date) -> str:
    sorted_signals = sort_signals(signals)
    top = sorted_signals[:5]
    watchlist = sorted_signals[5:]
    funds = sorted({tag for signal in signals for tag in signal.fund_tags})

    lines = [
        "# Coefficient Public Signal Briefing",
        "",
        f"**Prepared for:** Office of the CEO  ",
        f"**As of:** {as_of.isoformat()}  ",
        f"**Input scope:** {len(signals)} public signals across {len(funds)} fund areas",
        "",
        "## Executive Snapshot",
        "",
        f"- Highest-priority item: {top[0].title if top else 'No signals loaded'}",
        f"- Most represented funds: {', '.join(funds[:5]) if funds else 'None detected'}",
        "- Recommended use: scan for items that merit a forwardable note, internal owner assignment, or a light follow-up.",
        "- Calibration note: this briefing uses public information only and should be treated as an outside-in triage aid.",
        "",
        "## Priority Signals",
        "",
    ]

    for index, signal in enumerate(top, start=1):
        lines.extend(render_signal_markdown(index, signal))

    if watchlist:
        lines.extend(["## Watchlist", ""])
        for index, signal in enumerate(watchlist, start=1):
            lines.extend(render_signal_markdown(index, signal, compact=True))

    lines.extend(
        [
            "## Open Questions",
            "",
            "- Which items already have internal owners or existing workflows?",
            "- Which funds want a higher alert threshold to reduce noise?",
            "- Should confidence be calibrated against later outcomes, such as whether a signal led to a meeting, note, or decision?",
            "",
            "## Method Notes",
            "",
            "- Priority score combines stated importance with a small signal-type weight.",
            "- Confidence reflects the strength of the public support, not the importance of the underlying issue.",
            "- Fund relevance is assigned in the source data and can be reviewed manually before forwarding.",
        ]
    )

    return "\n".join(lines) + "\n"


def render_signal_markdown(index: int, signal: Signal, compact: bool = False) -> list[str]:
    title = f"{index}. [{signal.title}]({signal.url})"
    lines = [
        f"### {title}",
        "",
        f"- **Date:** {format_date(signal.published_date)}",
        f"- **Source:** {signal.source_name}",
        f"- **Relevant funds:** {', '.join(signal.fund_tags)}",
        f"- **Signal type:** {signal.signal_type}",
        f"- **Importance:** {signal.importance}/5",
        f"- **Confidence:** {signal.confidence}",
    ]
    if not compact:
        lines.extend(
            [
                f"- **Why it might matter:** {signal.summary}",
                f"- **Support:** {signal.support}",
                f"- **Suggested follow-up:** {signal.recommended_action}",
            ]
        )
    else:
        lines.append(f"- **Suggested follow-up:** {signal.recommended_action}")
    lines.append("")
    return lines


def build_html(markdown_text: str) -> str:
    body = []
    for raw_line in markdown_text.splitlines():
        line = raw_line.strip()
        if line.startswith("# "):
            body.append(f"<h1>{html.escape(line[2:])}</h1>")
        elif line.startswith("## "):
            body.append(f"<h2>{html.escape(line[3:])}</h2>")
        elif line.startswith("### "):
            body.append(f"<h3>{html.escape(line[4:])}</h3>")
        elif line.startswith("- "):
            body.append(f"<p class=\"bullet\">{html.escape(line)}</p>")
        elif line:
            body.append(f"<p>{html.escape(line)}</p>")
        else:
            body.append("")

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Coefficient Public Signal Briefing</title>
  <style>
    body {{ font-family: Arial, sans-serif; color: #1d2a22; line-height: 1.55; margin: 40px auto; max-width: 920px; padding: 0 20px; }}
    h1, h2, h3 {{ line-height: 1.2; }}
    h1 {{ border-bottom: 3px solid #4c7a5d; padding-bottom: 12px; }}
    h2 {{ margin-top: 34px; color: #244d36; }}
    h3 {{ margin-top: 24px; }}
    .bullet {{ margin: 6px 0 6px 22px; text-indent: -18px; }}
  </style>
</head>
<body>
{chr(10).join(body)}
</body>
</html>
"""


def write_outputs(markdown_text: str, output_path: Path, html_path: Path | None) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(markdown_text, encoding="utf-8")
    if html_path:
        html_path.parent.mkdir(parents=True, exist_ok=True)
        html_path.write_text(build_html(markdown_text), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build a Coefficient-style public signal briefing.")
    parser.add_argument("--input", default="data/signals.csv", help="CSV file of public signals.")
    parser.add_argument("--output", default="output/briefing.md", help="Markdown output path.")
    parser.add_argument("--html", default="output/briefing.html", help="Optional HTML output path. Use '' to skip.")
    parser.add_argument("--as-of", default=date.today().isoformat(), help="Briefing date in YYYY-MM-DD format.")
    args = parser.parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output)
    html_path = Path(args.html) if args.html else None

    signals = load_signals(input_path)
    markdown_text = build_markdown(signals, parse_date(args.as_of) or date.today())
    write_outputs(markdown_text, output_path, html_path)
    print(f"Wrote {output_path}")
    if html_path:
        print(f"Wrote {html_path}")


if __name__ == "__main__":
    main()
