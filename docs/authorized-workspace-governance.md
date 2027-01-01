# Authorized workspace governance with Recon-ng

This page describes a defensive operating pattern for Recon-ng: modular reconnaissance workspaces used to organize information about assets the operator owns. It is
written for operators reviewing their own attack surface. It does not describe
how to investigate, probe, or collect information about systems belonging to
anyone else, and every example identifier in this cookbook is synthetic, using
reserved example domains and documentation address ranges.

## Authorization and scope record

Before any run, write down the scope in a record that a reviewer can audit
later. Name the assets in scope by identifier, the person or team that owns
them, the approver who authorized the review, the date range in which the
review may run, and the question the review is meant to answer. Authorization
to review one domain or address range does not extend to a subsidiary, a
vendor, a customer, or a similarly named organization; each needs its own
record. If ownership of an identifier cannot be established from the asset
register, registrar account, or cloud account, leave it out of scope until it
can. Keep the scope record with the results, because findings without their
authorization context cannot be shared, retained, or defended later.

## Building the own-asset inventory

Treat each workspace as a case file for one authorized scope: one owned domain, one subsidiary, or one assessment with a named approver. Seed the workspace only with identifiers from the asset register, and let modules add context about those identifiers from public sources. Record which modules ran, with what options, and when, so the workspace can be audited later. A workspace that mixes scopes cannot be shared, retained, or deleted cleanly, so keep boundaries strict from the first run.

## Rate limits and source etiquette

Public sources and APIs are shared infrastructure with published limits.
Configure conservative request rates, honor provider quotas and terms, cache
results instead of re-querying, and stop when a source signals throttling
rather than retrying aggressively. API keys belong in the operator's secret
store, never in this repository, in shell history shared with others, or in
result files; record only that a keyed source was enabled and who owns the
key. Schedule recurring reviews at a cadence the sources can sustain, and
prefer a complete review of a narrow scope over a partial sweep of everything.

## Data handling and retention

Results describe the organization's own exposure, which makes them sensitive
even though every input was public. Store them with access limited to the
teams that own the findings, encrypt them at rest where the platform supports
it, and set a retention period tied to the review cadence: long enough to diff
against the next review and to prove a finding was remediated, short enough
that stale inventories do not accumulate. Redact personal data that is not
needed for remediation before sharing summaries, and never publish raw result
files. When retention expires, delete results and the scope record together,
or archive both under the same access rules as incident records.

## Validation against known assets

Validate by seeding a workspace with a known owned domain and confirming that discovered hosts match the DNS inventory, then check that the offline record-normalization pattern in this cookbook parses exported rows. Resource scripts used for repeatable runs should end cleanly and be reviewed like code, because a script that hangs at a prompt or runs an unintended module undermines the audit trail.

## False-positive triage

Modules return stale records, similarly named organizations, and hosts belonging to a vendor rather than the organization. Triage each row into confirmed-owned, vendor-managed, historical, or not-ours, and keep the module and source attached to the row. Deleting inconvenient rows destroys the evidence that a name was considered and dismissed.

## Failure modes

Module dependencies break, API keys expire, sources change their terms or formats, and long sessions accumulate state that nobody remembers creating. Snapshot the workspace before major runs, document key ownership without recording key values, and archive or delete workspaces when their authorization expires instead of letting them persist indefinitely.

## Reporting

Report findings as inventory deltas with owners and dates: what is newly
visible, what disappeared, what remains unexplained, and what was confirmed
expected. State coverage honestly, including sources that failed, quotas that
truncated results, and scopes that were excluded. A short report that a
service owner can act on is worth more than a raw dump, and every unexplained
item should leave the review with a named owner and a follow-up date. Close
the loop by re-running the same scope after remediation and recording that
the finding is gone, rather than assuming the fix worked.
