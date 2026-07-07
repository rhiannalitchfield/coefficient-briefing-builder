# Coefficient Briefing Builder

A small public-signal briefing system designed as a work sample for the Senior Operations Associate, Office of the CEO role at Coefficient Giving.

The tool turns a CSV of public updates into a concise briefing with:

- priority-ranked signals
- relevant fund areas
- confidence levels
- support notes
- suggested follow-ups
- Markdown and HTML output

It is intentionally simple and auditable. The goal is not to predict Coefficient's internal priorities. The goal is to show how an operations generalist can structure ambiguous public information into a useful decision-support artifact.

## Why This Exists

An Office of the CEO often has to notice what changed, decide what matters, and route attention without creating more noise. Coefficient's public materials emphasize ownership, calibration, reasoning transparency, and efficient workflows. This prototype applies those ideas to public-information monitoring.

## Quick Start

From this folder:

```cmd
python src\briefing_builder.py --input data\signals.csv --output output\briefing.md --html output\briefing.html
```

Then open:

```cmd
output\briefing.md
output\briefing.html
```

## Input Format

The CSV uses these columns:

- `title`
- `source_name`
- `url`
- `published_date`
- `summary`
- `fund_tags`
- `signal_type`
- `importance`
- `confidence`
- `support`
- `recommended_action`

Use `|` between multiple fund tags.

## Example Signal Types

- `decision`
- `policy`
- `funding`
- `research`
- `operations`
- `media`

## Design Choices

- **Public-only by default:** the demo avoids pretending to know internal priorities.
- **Structured uncertainty:** every signal includes confidence and support fields.
- **Action-oriented output:** each item has a suggested follow-up, not just a summary.
- **Auditable scoring:** ranking is simple enough to inspect and change.
- **No required dependencies:** the project can run with a standard Python install.

## What I Would Improve With Internal Context

- Tune the alert threshold by fund and by CEO preference.
- Add owners, routing rules, and escalation levels.
- Track whether signals led to meetings, decisions, grants, or no action.
- Add RSS/API ingestion for sources the team already trusts.
- Add a weekly review loop to measure false positives and missed signals.

## Tests

```cmd
python -m unittest discover -s tests
```

## Sample Output

A generated sample is included in `output\briefing.md` after running the command above.

This is an independent work sample based only on public information. It is not affiliated with or endorsed by Coefficient Giving.
