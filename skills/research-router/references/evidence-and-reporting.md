# Evidence labels and reporting

## Two independent labels

Label every non-trivial claim on both axes:

- **Confidence** — `verified` (supported by multiple credible sources or
  authoritative evidence), `single-source` (found but not independently
  confirmed), or `reasoned` (inference or synthesis, not directly established
  by a source).
- **Source authority** — `primary` (the thing itself: vendor documentation,
  source code, licence text, API response, or direct observation), `secondary`
  (analysis or commentary about the primary source), or `tertiary` (summary,
  aggregation, or hearsay).

These axes are independent. Three agreeing blogs are `verified`/`tertiary`, not
`verified`/`primary`. Never present a `reasoned` or `single-source` claim with
`verified` confidence, and never use a citation's presence to imply it was
authoritative.

When a child skill already returns labels, preserve them. When it does not,
apply these labels at final synthesis.

## Primary-source-first

For a claim about a tool, product, price, licence, or API, consult that thing's
own documentation, source, or API before third-party commentary, and cite the
primary source first. If only third-party sources were available, say so
explicitly.

## Executable verification recipes

For each claim below `verified`/`primary`, state the exact command, file, URL,
or observation that confirms it. "Verify this" alone does not satisfy the rule.
For example, name the attribute to inspect in the installed package or the exact
API endpoint and expected value.

## Version and date pinning

Attach the inspected version, the date, or both to claims about software
behaviour, pricing, licensing, or defaults, and note that the claim is a
snapshot. Unpinned volatile claims cannot be re-checked later.

## Gaps and conflicting sources

- Where no reliable source exists, write "no reliable source found" and state
  what would settle it. Do not fill the gap with plausible text.
- When sources disagree, report the attributed range and name which source is
  primary rather than silently choosing one.

## Reporting shape

Lead with the answer or recommendation, then support it:

1. **Answer or recommendation** — or "insufficient evidence" / "no clear
   winner" with the deciding criteria and what would settle it.
1. **Brief** — answerable question, scope class (`narrow`, `comparative`,
   `broad`), route or pipeline used.
1. **Findings or options** — comparative results use a table before prose;
   claims carry their confidence and source-authority labels.
1. **Verification** — recipes for below `verified`/`primary` claims and
   version/date pins for volatile claims.
1. **Uncertainty and dissent** — missing angles, failed agents, conflicting
   evidence, and unresolved disagreements, kept rather than averaged away.
1. **Sources** — citations, primary sources first, with retrieval dates for web
   sources where available.

Scale depth to the scope class: a narrow lookup is a direct answer with its
source, not a multi-section report. A comparative answer names the winner in
its first lines and shows the comparison table. A broad answer may use the
fuller report shape.
