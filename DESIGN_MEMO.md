# Design Memo: Public-Signal Briefing System

## Summary

I built a lightweight briefing generator that converts public information into a structured Office of the CEO update. It is meant to demonstrate how I approach ambiguous operations problems: define the user need, impose useful structure, preserve uncertainty, and make the output easy to act on.

## Problem

Coefficient Giving works across many funds and public-facing priorities. Even from the outside, there is a lot to track: fund launches, methodology updates, AI governance developments, global health R&D, lead exposure, forecasting, and organizational scaling.

The operational problem is not just "find information." It is "help a busy decision-maker quickly understand what changed, why it might matter, and what to do next."

## Prototype

The prototype takes a CSV of public signals and generates:

- a concise executive snapshot
- priority-ranked signal summaries
- relevant fund tags
- confidence and support notes
- suggested follow-up actions
- Markdown and HTML outputs

## Why This Fits Coefficient

The system is designed around four public Coefficient values:

- **Ownership:** it turns an underspecified monitoring problem into a usable workflow.
- **Openness:** it makes sources and support visible.
- **Calibration:** it separates importance from confidence.
- **Inclusiveness:** it is readable, lightweight, and easy for non-engineers to inspect.

It also borrows from Coefficient's reasoning transparency norms: key takeaways first, support for claims, and visible uncertainty.

## Limitations

This is an outside-in demo. It does not know Coefficient's internal priorities, meeting rhythms, trusted sources, or owner map. Some included public examples are placeholders for what a live monitoring feed would provide.

The scoring model is intentionally simple. A real deployment should tune it against user feedback and later outcomes.

## What I Would Ask Internal Users

- Which kinds of public signals most often become useful internal notes?
- Which signals waste attention?
- Which fund areas need faster escalation?
- Who should receive which kinds of updates?
- What would make this too noisy to be worth using?

## Next Iteration

I would add source ingestion, owner routing, weekly feedback labels, and a dashboard showing which signals turned into concrete actions.
