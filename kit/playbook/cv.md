# CVs: how they are read, and the rules

## Who reads a CV, in order
1. **Parser (ATS).** Pulls text into fields. Breaks on columns, tables, text boxes, headers and footers, creative headings, icons, and sometimes em dashes and curly quotes. `cv.py` makes a single-column, text-based PDF with contact details in the body and standard headings.
2. **AI screen.** Many trackers (Ashby, Greenhouse, Workday and others) now turn the job description into criteria and mark each applicant meets / doesn't meet / unclear, citing lines from the CV. Every likely requirement needs explicit, quotable evidence in the posting's words. That is what `criteria` in a variant checks.
3. **Recruiter search.** Lists sort newest first and are filtered by keyword. Apply early and use exact terms ("Salesforce", not "a CRM"; "AWS", not "cloud").
4. **Human skim.** Seconds per CV. The title, the current role and the top third decide it.

## Rules
- One tailored variant per application. The headline mirrors the posting's title where true.
- Order: Summary, Experience, (Projects), Skills, Education, then extras (certifications, languages, publications) as the field expects. Career changers or new graduates can put Projects or Education higher.
- The summary and first role carry the posting's must-haves. Check with `keywords` in the variant.
- Each bullet: action + what it was for + how (tools, methods), in the posting's words. Lead each role with its most relevant bullet for this posting.
- Honest scope beats invented metrics: "a team of eight", "200 workshop participants", "used by about a thousand developers". No number is fine. A polished, metric-stuffed CV reads as AI-written, and every number gets asked about.
- Projects: at most two or three, one bullet each, picked because they add evidence the work history lacks.
- Older or less relevant roles go in `experience.compact` (one line each).
- One full page is the target; two only if both are full. A near-empty second page looks like a slip (`check.py` flags it). Cut words, don't shrink fonts or margins.
- File name `<Name>_CV_<Company>.pdf`.
- The CV must match LinkedIn and any public site. Screeners cross-check.
- Every claim comes from `me/facts.md`. Reword and reorder freely; never add.

## Variant JSON (overrides only)
```json
{
  "output": "Maya_Ortiz_CV_Tidewater",
  "headline": "Senior Backend Engineer: Python, PostgreSQL, data pipelines",
  "summary": "...",
  "experience": {"items": {"parcelwise": {"bullets": ["...", "..."]}}},
  "skills": [["Backend", "..."], ["Data", "..."]],
  "keywords": ["Python", "PostgreSQL", "Kafka"],
  "criteria": [{"criterion": "Has run production data pipelines", "evidence": ["event pipeline", "kafka"]}]
}
```
Dicts merge key by key; lists replace whole. A role can keep stock bullets in `library` and pick with `use`.

## Self-review before showing a CV
- Skimming only the top third, would a recruiter know the title, the core skills and the strongest proof?
- Does every posting requirement have a quotable line (`criteria`)?
- Does each role open with its most relevant bullet for this posting?
- Anything that could read as stale or unexplained: a gap, a "Present" role with nothing current, a long stint in an unrelated field? Address it with a true line or leave it for the form.
- Any claim they couldn't defend for five minutes in an interview? Cut it.
- Any noise for this role (old tools, unrelated skills)? Cut it to make room.
