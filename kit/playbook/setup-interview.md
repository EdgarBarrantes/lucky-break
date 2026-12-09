# Setup interview: question bank and how to write facts

Pick from these; don't ask them all. Small batches, most useful first. Skip what the imported CV already answers clearly.

Ask in the person's language; the bank below is in English only because the kit is. Translate the questions naturally, and store their answers in their language (keep the field keys and the `setup:` line in English).

## Languages (ask first, in one question if you can)
0a. The language to talk in is the one they write in; don't ask when it is obvious.
0b. Which language(s) will your CVs and applications be in? Do you need CVs in more than one? (If two or more, plan one base CV per language, see `cv.md`.)

## Targets and logistics
1. Which job titles would you be happy to see on an offer? Which would you take to get income soon?
2. Remote, hybrid or on-site? Which cities? How much travel is fine?
3. Employee, contract or freelance? Full-time only?
4. Lowest pay you'd accept, and what you'd ask for (currency, gross or net, per year, month or hour)?
5. How soon does income matter (weeks, months)?
6. Where can you legally work? Do you need sponsorship anywhere?
7. Earliest start date or notice period?
8. Companies, industries or missions you'd love, and ones you won't work for?
9. Anything that must never appear publicly (your city, a project, a reason for leaving)?

## Each role (newest first; older ones briefly)
10. What did the company do, and what were you there to do?
11. What did you own end to end? What would have broken without you?
12. Your proudest piece of work there: what was it, who used it, what changed?
13. Tools, methods, systems you used daily (the names a job posting would use)?
14. Who did you work with (customers, designers, executives, patients, students)? Did you lead, mentor, train or hire anyone?
15. Any real numbers: users, revenue, time or money saved, team size, volume handled? Estimates are fine if labelled; none is fine too.
16. Why did you leave? (One short neutral line we can reuse.)

## Cross-cutting stories
17. A mistake or failure, and what you do differently since.
18. A disagreement you handled well.
19. Something you made faster, cheaper, simpler or safer.
20. A time you learned something new quickly because the job needed it.
21. Praise you got (reviews, recommendations, awards) that you'd be happy to have quoted.

## Everything else
22. Education, certifications, licences and registrations (with years only if you want them shown; for regulated jobs, the exact name and registering body).
23. Languages and levels (CEFR A1 to C2 if they know it, or their own words).
24. Side projects, volunteering, talks, writing, open source, competitions.
25. Gaps in your history and how you'd like them described.

## Voice
26. Paste something you wrote and liked (a message, a letter, a post).
27. Phrases that make you cringe in cover letters?
28. Casual or formal by default?

## Writing a fact
One section per thing, id in kebab-case:

```markdown
## support-onboarding
- when: 2023
- where: Acme Ltd
- tags: onboarding, training, documentation, process improvement, mentoring
- status: confirmed
- fact: Rewrote new-hire onboarding for the 12-person support team: a two-week plan, a shadowing rota and a searchable FAQ.
- numbers: time to work alone went from about 8 weeks to about 4 (team lead's estimate)
- cv: Rebuilt support onboarding (two-week plan, shadowing rota, searchable FAQ), halving the time new hires needed to work alone.
- story: New hires kept asking the same 30 questions. I wrote them down and built the plan around them. Learned to measure before changing things.
```

- `tags` are the words a posting would use: tools, skills, domains, soft skills. They drive search, so be generous, but each tag must still be true of the fact. Tags are not claims: CV text, skills lists and answers come only from `fact`, `cv`, `numbers` and `story`. Include the terms in each language the person will apply in (for example `onboarding, incorporación, accueil des nouveaux`).
- `fact` is the plain truth with context; `cv` is the polished bullet; `story` is the interview version.
- `facts.py --lint` needs `when`, `where`, `tags`, `status` and `fact` on every fact. Never write a placeholder such as "(to confirm)" in a field: use the best true value they gave ("ongoing" for something current), or leave an optional field out and mark the fact `check`.
- Things they said: `confirmed`. Things you drafted from a document or inferred: `check` until they confirm. True but not for public use: `private`, only when the person asked to keep it private (a missing licence or degree is a gap, not private).
- Fields for people outside software: shift pattern, ward or class size, caseload and licence names are honest scope; put them in `fact` and `numbers`.
- Extra fields are fine (`answer:` for a reusable form answer, `public:` for how to phrase it publicly).
