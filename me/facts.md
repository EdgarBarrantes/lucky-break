# Fact bank

Everything you have done that could go on a CV, in a form or in an interview, one fact per section. CVs, cover letters, form answers and interview stories are all built from here, so they stay consistent and true. Search it with `python3 kit/scripts/facts.py "<keywords>"` or `--file <posting>`.

Rules:
- Only things you said. Claude never adds anything you didn't tell it.
- `status`: `confirmed` (you said it), `check` (Claude drafted it from a document or inferred it; confirm before use), `private` (true, but never name it publicly).
- `numbers`: only real ones. No number is fine; a made-up one is not.
- `tags`: the words a job posting would use for this (skills, tools, domains, soft skills).

You can write facts in your own language. The field names below (`when`, `where`, `tags`, `status`, `fact`, `cv`, `story`, `numbers`) and the status words stay in English because the scripts read them. Add tags in each language you will apply in.

Fields: `when`, `where`, `tags`, `status`, `fact` (what happened, plainly), `cv` (a ready bullet), `story` (the interview version: situation, what you did, what changed, what you learned), `numbers`.

<!-- Example (copy the shape, delete this comment):

## onboarding-revamp
- when: 2023
- where: Acme Ltd
- tags: onboarding, process, training, documentation, mentoring, operations
- status: confirmed
- fact: Rewrote the new-hire onboarding for the support team: a two-week plan, a shadowing rota and a searchable FAQ. New hires used to take about two months to work alone.
- numbers: time to work alone went from about 8 weeks to about 4 (team lead's estimate)
- cv: Rebuilt support onboarding (two-week plan, shadowing rota, searchable FAQ), halving the time new hires took to work alone.
- story: Noticed new hires asked the same 30 questions. Wrote them down, then built the plan around them. Learned to measure before changing things.
-->
