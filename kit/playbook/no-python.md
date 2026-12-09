# No Python: the CV and letter still get made

Many Windows and Mac computers have no Python. The person must still get a CV they can open. Never ask them to type a command and never show one.

## When the CV is due and Python is missing
1. Write the CV yourself as one HTML file, `jobs/cv/pdf/<Name>_CV.html` (a variant: `<Name>_CV_<Company>.html`), from `me/cv.json` (or the variant merged over it). Same section order and headings as the PDF (`"lang"` or `"headings"`, see `cv.md`), same facts, nothing added.
2. Open it for them: Windows `cmd /c start "" "<file>"`, macOS `open "<file>"`, Linux `xdg-open "<file>"`.
3. Say: "I have opened your CV in your browser. To save it as a PDF: press Ctrl+P (Cmd+P on a Mac), choose Save as PDF and save it in the same folder." Say "I have opened" only if the command succeeded; otherwise say where the file is (as in `CLAUDE.md`, "Language") and give the Ctrl+P sentence.
4. Review it by reading it against the checklist in `cv.md` ("Self-review"), because `check.py` cannot run.
5. A letter is the same method: one page, the name and contact line on top, the text in paragraphs, saved as `jobs/cv/pdf/<Name>_<word for letter>_<Company>.html` (words: `applying.md`). Also keep the letter text in `jobs/postings/<company>-letter.txt`, as `applying.md` says.

The tracker and the fact search also need Python. Without it, edit the two CSV files (`jobs/applications.csv`, `jobs/prospects.csv`) and read `me/facts.md` directly. Say nothing about that.
A `python3` that prints nothing useful or opens the Windows Store counts as Python missing.

## The one offer
After they have their CV, say once: a free program called Python would let you make the PDF directly and check it automatically. Offer it only where you can run an installer after their yes (Windows: `winget install -e --id Python.Python.3.12 --accept-package-agreements --accept-source-agreements`); afterwards a new chat is needed, so tell them to open one; after an install the scripts are run with `py` (not `python3`). Where you cannot, say nothing about Python. Write `offered: install Python (YYYY-MM-DD)` under Decisions in `jobs/STATUS.md` and never mention it again unless they ask.

## HTML skeleton
Fill it in. One column, system fonts, no images, no scripts, no external files. Set `lang` to the CV's language. Page size: `A4`, or `Letter` for the US and Canada (the profile's paper size). `<title>` is the file name without `.html` (so the saved PDF gets that name). Leave out sections that are empty.

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Name_CV</title>
<style>
@page { size: A4; margin: 0; }
body { font-family: Arial, Helvetica, sans-serif; font-size: 10pt; line-height: 1.35; color: #1a1a1a; margin: 0; padding: 14mm 17mm 12mm 17mm; }
h1 { font-size: 20pt; margin: 0; }
.tag { color: #0b6fa4; font-size: 10.5pt; margin: 2px 0; }
.contact { color: #555; font-size: 9pt; margin: 2px 0 6px; }
h2 { color: #0b6fa4; font-size: 10pt; text-transform: uppercase; border-bottom: 1px solid #ccc; margin: 12px 0 4px; padding-bottom: 2px; }
h3 { font-size: 10.4pt; margin: 8px 0 0; }
.when { color: #555; font-style: italic; font-size: 9pt; margin: 0; }
ul { margin: 2px 0 0; padding-left: 14px; }
p { margin: 3px 0; }
h3, h2 { page-break-after: avoid; }
li, h3 { page-break-inside: avoid; }
</style>
</head>
<body>
<h1>Name</h1>
<p class="tag">Headline</p>
<p class="contact">City | email | link</p>
<h2>Summary</h2>
<p>Summary text.</p>
<h2>Experience</h2>
<h3>Role, Employer</h3>
<p class="when">2020 to 2024</p>
<ul><li>Bullet.</li></ul>
<h2>Earlier roles</h2>
<ul><li><b>Role</b>, 2015 to 2018: one line.</li></ul>
<h2>Skills</h2>
<p><b>Label:</b> text</p>
<h2>Education</h2>
<p>Qualification, school, year</p>
</body>
</html>
```

Order: summary, experience, projects, skills, education, then extra sections, as in `cv.json`. For a letter, drop the sections: name and contact line, then the paragraphs, with `font-size: 11pt` and wider body padding (20mm 24mm). Escape `&`, `<` and `>` in the text. No em dashes, en dashes or curly quotes.
