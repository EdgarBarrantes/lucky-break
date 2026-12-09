# CVs: how they are read, and the rules

## Who reads a CV, in order
1. **Parser (ATS).** Pulls text into fields. Breaks on columns, tables, text boxes, headers and footers, creative headings, icons, and sometimes em dashes and curly quotes. `cv.py` makes a single-column, text-based PDF with contact details in the body and standard headings.
2. **AI screen.** Some trackers now offer AI screening that turns the job description into criteria and marks each applicant as meets / doesn't meet / unclear, citing lines from the CV. Every likely requirement needs explicit, quotable evidence in the posting's words. That is what `criteria` in a variant checks.
3. **Recruiter search.** Lists sort newest first and are filtered by keyword. Apply early and use exact terms ("Salesforce", not "a CRM"; "AWS", not "cloud").
4. **Human skim.** Seconds per CV. The title, the current role and the top third decide it.

## Rules
- One tailored variant per application. The headline and summary use only titles the person has actually held (exactly as held, for example "Assistant store manager" stays that, not "Store manager"), or a plain description of what they do. A target title they have not held appears only as a clearly marked aim where the local convention has one (French "Objectif : ...", or a summary sentence "seeking a store manager role"), never as their title. Never coin a title.
- Order: Summary, Experience, (Projects), Skills, Education, then extras (certifications, languages, publications) as the field expects. Career changers or new graduates can put Projects or Education higher. For fields that differ a lot, see "Other fields" below.
- The summary and first role carry the posting's must-haves. Check with `keywords` in the variant.
- Each bullet: action + what it was for + how (tools, methods), in the posting's words. Lead each role with its most relevant bullet for this posting.
- Honest scope beats invented metrics: "a team of eight", "200 workshop participants", "used by about a thousand developers". No number is fine. A polished, metric-stuffed CV reads as AI-written, and every number gets asked about.
- Projects: at most two or three, one bullet each, picked because they add evidence the work history lacks.
- Older or less relevant roles go in `experience.compact` (one line each).
- A role's date line has no nested brackets (no "(2021 to 2023 (part time))"): one pair at most, or a comma.
- Months are lower case in languages that write them so (`it`, `es`, `fr`, `pt`, `nl`: "marzo 2021", not "Marzo 2021"); German and English capitalise them.
- One full page is the target; two only if both are full. A near-empty second page looks like a slip (`check.py` flags it). Cut words, don't shrink fonts or margins.
- File name: the base CV builds `<Name>_CV.pdf` unless cv.json sets `"output"`. A variant sets `"output"` to `<Name>_CV_<Company>`.
- The CV must match LinkedIn and any public site. Screeners cross-check.
- Every claim comes from `me/facts.md`. Reword and reorder freely; never add.

## Other fields (not software)
The structure above fits any field, but the content does not. Look at the example closest to the person's field and language in the kit's `examples/` folder (the skills give its location; `maya` software in English, `lucia` nursing in Spanish, `claire` executive assistant in French, `jonas` industrial maintenance in German), and ask what a hiring manager in their field looks for first.
- **Licences and registrations near the top** where the field requires them (nursing, teaching, trades, law, driving, security, childcare, food handling, and similar): the exact name, the registering body or country if it matters, the number only if the person wants it shown, and the dates. Put them in the contact area, the summary or a short block under it, whichever the field's CVs do. Nobody in a regulated job gets read without them.
- **Certifications with dates**, including renewals and expiry where relevant (first aid, forklift, a safety card, a language exam).
- **Honest scope instead of metrics.** Shift patterns, ward or unit size, number of beds, class size and age group, caseload, covers or tables served, size of crew or fleet, budget handled, number of customers per day. These are real numbers the person knows; ask for them.
- **Leave out "Projects"** when the field does not use it. Use the space for training, placements, volunteering or professional memberships if the field values them.
- **Education placement.** Regulated professions and new graduates often put Education and placements (clinical, teaching practice, apprenticeship) high, above or right after the summary. Experienced people put it after Experience.
- **Career changers.** Lead with the transferable evidence, say plainly in the summary what they are moving to and why, and name the training that backs it. Do not hide the old field or dress it up as the new one.
- **Returners and gaps.** State a gap plainly and truthfully in one line (caring for family, illness, study, travel, relocation, redundancy), only as much as the person is happy to share, and follow with what they did or kept up. Never stretch dates to hide a gap. Formats, dates and whether to mention it at all vary by country: `languages.md`.

## Language and headings
- `"lang"` at the top level of cv.json sets the section headings in the PDF, the text copy and the checker: `"en"` (default), `"es"`, `"fr"`, `"de"`, `"it"`, `"pt"`, `"nl"`. Set it from the language the CV is written in. With `"fr"` the headings are "Expérience professionnelle" and the like, and label separators get a space before the colon ("Outils : ...") automatically.
- `"headings"` overrides single headings and wins over `"lang"`. The headings for `it` are Profilo, Esperienza professionale, Competenze, Istruzione e formazione; for `pt` Perfil, Experiência profissional, Competências, Formação; for `nl` Profiel, Werkervaring, Vaardigheden, Opleiding. Any other language is supported by setting every heading by hand, for example `"headings": {"summary": "...", "experience": "...", "projects": "...", "skills": "...", "education": "...", "compact": "..."}`.
- Someone who needs two languages keeps one base CV per language (`me/cv.json`, `me/cv.es.json`, each with its own `"output"` and `"lang"`; without `"output"` the PDF is named `<Name>_CV`, so give the second base a different one) and builds with `--base`: `python3 kit/scripts/cv.py --base me/cv.es.json jobs/cv/<company>.json`, then `check.py` with the same arguments. Variants are written in the language of the base they are built on.
- Names with characters outside Western European alphabets (Polish, Greek, Cyrillic and others) work automatically with a bundled font. Scripts such as Chinese, Japanese, Arabic or Hebrew need a font file that has those characters: name it in cv.json as `"font": {"regular": "path/to/Font-Regular.ttf", "bold": "path/to/Font-Bold.ttf", "italic": "path/to/Font-Italic.ttf"}`.
- Country conventions (photo, date of birth, length, letter, language levels) are in `languages.md`. Keywords in the posting's own language matter as much as in English.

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
- Does "years of experience" match the dates (count from the earliest relevant role)? Never round up.
- Any noise for this role (old tools, unrelated skills)? Cut it to make room.
