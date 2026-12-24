# CVs: how they are read, how to write one, how to check it

Use with `cv-template` (the file to fill) and `languages` (country customs). Write the CV in the posting's language unless the profile says otherwise.

## Who reads a CV, in order
1. **Parser (ATS).** Pulls text into fields. Breaks on columns, tables, text boxes, headers and footers, creative headings, icons, and sometimes em dashes and curly quotes. The template is one column of real text with contact details in the body and standard headings.
2. **AI screen.** Some trackers turn the job description into criteria and mark each applicant as meets, does not meet or unclear, citing lines of the CV. Every likely requirement needs explicit, quotable evidence in the posting's own words.
3. **Recruiter search.** Lists sort newest first and are filtered by keyword. Apply early and use exact terms ("Salesforce", not "a CRM"; "forklift licence", not "machinery").
4. **Human skim.** Seconds per CV. The title, the current role and the top third decide it.

## Writing rules
- One tailored CV per application. The headline and summary use only titles the person has actually held, exactly as held ("Assistant store manager" stays that, not "Store manager"), or a plain description of what they do. When the person gave no job title, ask for it; never coin one. Until they answer, describe the work in a plain phrase and mark the title as open. A target title they have not held appears only as a clearly marked aim where the local convention has one (French "Objectif : ..."; or a summary sentence "seeking a store manager role"), never as their title. Never coin a title. A fact's id (its heading) and its tags are your own labels, never a job title: take titles only from the person's words in the profile, fact or cv lines.
- Order: summary, experience, projects, skills, education, then extras (certifications, languages, publications) as the field expects. Career changers or new graduates can put projects or education higher.
- The summary and first role carry the posting's must-haves, in its words, where true. Note the must-have terms first (tools, skills, field words), and make sure each true one appears, the important ones in the top third.
- Each bullet: action + what it was for + how (tools, methods), in the posting's words. Lead each role with its most relevant bullet for this posting.
- Bullets start with a verb and never use "I" or "my". Do not repeat the same number or phrase in several bullets of one role, and do not pad a thin role with filler lines: a role with little to say gets one good line, or goes in the earlier-roles block.
- Do not add frequency, scope, size or quality words the fact does not contain ("every shift", "daily", "large", "fast-paced"). Do not say the same thing twice in one document.
- Honest scope beats invented metrics: "a team of eight", "200 workshop participants". No number is fine. A metric-stuffed CV reads as written by a machine, and every number gets asked about.
- Projects: at most two or three, one bullet each, only when they add evidence the work history lacks.
- Older or less relevant roles go in the "Earlier roles" block, one line each.
- A date line has no nested brackets. Use one date format everywhere in the CV.
- The CV must match LinkedIn and any public site. Screeners cross-check.
- Every claim comes from `me/facts.txt` (the `fact`, `cv`, `numbers` and `story` lines, never `tags`). Reword and reorder freely; never add. Use a `check` fact only after a yes; never use or name a `private` one.
- Keep years of experience honest: count from the earliest relevant role and never round up.

## Tailoring
1. Save the posting if it is not saved (folder mode: in `jobs/postings/`; chat mode: its key lines go into Open drafts or the Openings or Applications notes). Read `me/facts.txt` and pick the facts whose content and tags match what the posting asks.
2. Write `jobs/cv/Firstname_Lastname_CV_Company.html` (folder mode; in chat mode only the file name, handed over as in `portable-file`) from the template: headline, summary, bullets reordered and reworded with the posting's terms, skills reordered, noise cut.
3. A missing must-have is either missing evidence (search the facts again, or ask the person, then add a true fact and bullet) or a real gap (leave it out of the CV; address it in the form only if asked).
4. Go through the read-through below, then tell the person where it is.

A first or general CV has no posting: use the person's targets from the profile in place of the posting.

## Other fields (not software)
The structure fits any field; the content does not. Ask what a hiring manager in their field looks for first.
- **Licences and registrations near the top** where the field requires them (nursing, teaching, trades, law, driving, security, childcare, food handling): the exact name, the registering body or country if it matters, the number only if the person wants it shown, the dates. Put them in the contact area, the summary or a short block under it, as the field's CVs do.
- **Certifications with dates**, including renewals and expiry (first aid, forklift, a safety card, a language exam).
- **Honest scope instead of metrics:** shift patterns, ward or unit size, beds, class size and age group, caseload, covers or tables served, crew or fleet size, budget handled, customers per day. Ask for them.
- **Leave out "Projects"** when the field does not use it. Use the space for training, placements, volunteering or professional memberships.
- **Education higher up** for regulated professions and new graduates (placements, teaching practice, apprenticeship).
- **Career changers:** lead with the transferable evidence, say plainly in the summary what they are moving to and why, name the training that backs it. Do not hide the old field.
- **Returners and gaps:** state a gap plainly and truthfully in one line, only as much as the person is happy to share, then what they did or kept up. Never stretch dates to hide a gap.

## Section headings by language
Set the `lang` code on the `html` tag and use these. Any other language: write the same five headings in that language, and ask the person if unsure.

| Code | Summary | Experience | Projects | Skills | Education | Earlier roles |
|---|---|---|---|---|---|---|
| en | Summary | Experience | Projects | Skills | Education | Earlier roles |
| es | Perfil profesional | Experiencia profesional | Proyectos | Competencias | Formación | Experiencia anterior |
| fr | Profil | Expérience professionnelle | Projets | Compétences | Formation | Expériences antérieures |
| de | Profil | Berufserfahrung | Projekte | Kenntnisse | Ausbildung | Frühere Stationen |
| it | Profilo | Esperienza professionale | Progetti | Competenze | Istruzione e formazione | Esperienze precedenti |
| pt | Perfil | Experiência profissional | Projetos | Competências | Formação | Experiências anteriores |
| nl | Profiel | Werkervaring | Projecten | Vaardigheden | Opleiding | Eerdere functies |

- French puts a space before a colon: "Outils : ...". Other languages: no space.
- German graduates may head education "Ausbildung und Studium" or "Studium"; A languages line or section uses the local word: Languages, Idiomas, Langues, Sprachkenntnisse, Lingue, Línguas, Talen. Other conventions (photo, personal details, length): `languages`.
- Months are lower case in `es`, `fr`, `it`, `pt` and `nl` ("marzo 2021", not "Marzo 2021"); English and German capitalise them. A date range uses one style throughout: "Mar 2021 to Present", "marzo 2021 a la actualidad", "mars 2021 à aujourd'hui", "03/2021 - heute". Use the right words for "to" and "present" in the language.
- Names and characters outside Western European alphabets work as they are inside the document: the file is UTF-8 and the browser picks a font that has them. The file's own name uses plain ASCII letters (Lefevre_CV, not Lefèvre_CV), but the name written in the document keeps its accents and characters.

## Checks while you write (what a parser or screener trips on)
- No tables, columns, text boxes, headers or footers carrying content, icons or text in images. No photo unless the person wants it and the country's custom is clear (`languages`); then it is their own decision and not in this template.
- Standard section names (above), never creative ones ("My journey", "What I bring").
- Contact details as plain text in the body: email, city, phone (`cv-template`), profiles written out.
- No em dashes, en dashes or curly quotes. Straight apostrophes with the letters around them ("l'annonce").
- Dates in one format; no overlaps or gaps you did not state; months in the right case for the language.
- Length: one full page, or two only if both are full. Cut words, never shrink the type.
- No invented facts; no hedged fact written as certain; nothing private; no title the person never held.

## Read-through checklist (do this on your own output before telling the person it is ready)
Re-read the file you wrote, top to bottom.
1. Skimming only the top third, would a recruiter know the title, the core skills and the strongest proof?
2. Does every must-have in the posting that is true for the person have a quotable line, in the posting's words?
3. Does each role open with its most relevant bullet?
4. Is every line traceable to a fact (not a `check` fact without a yes, not a private one)? Any claim they could not defend for five minutes in an interview? Cut it.
5. Anything that could read as stale or unexplained (a gap, a "Present" role with nothing current, a long stint in an unrelated field)? Address it with a true line or leave it for the form.
6. Do the years of experience match the dates?
7. Headings are the standard words for the language; no empty section; no tables, columns or images; no scripts and nothing loaded from outside the file in the HTML.
8. Month names, date style, apostrophes and dashes are right for the language; the HTML tags are all closed; `&` is escaped.
9. Length: about one page (55 to 60 lines at 10pt), two only if both are full.
10. Any noise for this role (old tools, unrelated skills)? Cut it to make room.

## Telling the person where it is
Once ever, with the first CV you hand over (also to someone already using this), say in one plain sentence that their job-search files are not locked and can hold personal things (work permit or visa, lowest pay, private matters they told you, names of recruiters or interviewers, a copy of an old CV), so they should share only the CV and letter files. In chat mode say it of `my-job-search.txt`, and name only what it holds. When that sentence is in the reply, write `told: personal details (YYYY-MM-DD)` under Decisions, and never otherwise; once the line is there, never say it again. It is on top of the sentences below.

One or two plain sentences, no jargon, no mention of checks. Say all three: the folders to click through and the file's name (for example: open the folder "jobs", then "cv", and double-click Maria_Lopez_CV_Tidewater.html); that it opens in their browser; and, the first time in a chat, how to save it as a PDF (later just the file's name), with both keys: "press Ctrl+P (Cmd+P on a Mac), choose Save as PDF and save it"; add that if the page shows a date or a file name at the top or bottom, they should untick "Headers and footers" in the print window. Do not try to open the file or run anything. In chat mode there are no folders to click through: hand the page over as a file (or an artifact) and say "Here is your file, [name]." Never say where on their device the file went. The first time in a chat, give the same two lines about the browser and the PDF; on a phone say it works best from a computer, as `portable-file` says. Then hand over the updated `my-job-search.txt`. In folder mode ask whether anything is wrong (in chat mode ask nothing in the reply that hands over files, and list nothing still open); put corrections to facts in `me/facts.txt` too. If the work is in a `job-search` subfolder, start the folder names with it. After the first CV, write `jobs/STATUS.txt` (the main instructions, Session end) and, in folder mode, where the country's custom expects a cover letter (`languages`), offer one once ever (`offered: cover letter`, `letters`); in chat mode that offer waits for a reply that hands over no file (`portable-file`).
