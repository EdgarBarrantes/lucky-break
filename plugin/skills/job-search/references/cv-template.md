# CV template (one self-contained HTML file)

Write each CV as one HTML file in `jobs/cv/` (in chat mode, a file with the same name), named `Firstname_Lastname_CV.html` (plain ASCII letters only, no accents or spaces: Lefevre, not Lefèvre; the name inside the document keeps its accents) for the general CV and `Firstname_Lastname_CV_Company.html` for one made for a company (letters: `letter-template`). Fill the template below, keeping the structure. Rules for the file:

- One column. System fonts only. Real text. No images, no tables, no columns, no icons, no scripts, nothing loaded from outside the file, no web fonts.
- `lang` on the `html` tag is the CV's language code (`en`, `es`, `fr`, `de`, `it`, `pt`, `nl`). `<title>` is exactly the file name without `.html`, so the saved PDF gets that name and the browser has no other title to print.
- Page size: `A4`, or `Letter` for the US and Canada (the profile's paper size). Change it in the `@page` rule only.
- Keep `@page { margin: 0 }` and put the margins as padding on the `.page` wrapper (with `box-decoration-break: clone`, so a second page gets the same top margin). With a page margin of zero the browser has no room to print its own date, title and file path on the PDF. Never put a margin in `@page`.
- Section headings are the words for the CV's language in `cv`. Keep this order: summary, experience, projects, skills, education, then extra sections the field expects. Leave out any section that is empty; never leave a heading with nothing under it.
- In the text, write the ampersand, less-than and greater-than signs as their HTML entity names. Write accented letters directly (the file is UTF-8). No em dashes, en dashes or curly quotes.
- Contact details are plain text in the contact line (email, phone, city, a profile written out as text). The phone number goes on the CV unless they asked to leave it off (then note that on the profile's `Phone` line). A profile or file from an earlier version may call that line `Phone (forms only)`: that wording was not their choice, so it is the same field and the number goes on the CV; rename it to `Phone` on the next write.
- Never shrink fonts or margins to cram. If the CV runs past two pages, cut words. The sizes below are the smallest allowed.

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Firstname_Lastname_CV</title>
<style>
@page { size: A4; margin: 0; }
html { background: #ffffff; }
body {
  margin: 0;
  font-family: Arial, Helvetica, "Segoe UI", sans-serif;
  font-size: 10pt;
  line-height: 1.38;
  color: #1a1a1a;
}
.page {
  box-sizing: border-box;
  max-width: 210mm;
  margin: 0 auto;
  padding: 15mm 17mm 14mm 17mm;
  box-decoration-break: clone;
  -webkit-box-decoration-break: clone;
}
h1 { font-size: 21pt; line-height: 1.15; margin: 0 0 2px; }
.headline { font-size: 11pt; color: #0b5c8a; margin: 0 0 3px; }
.contact { font-size: 9pt; color: #444444; margin: 0 0 8px; }
h2 {
  font-size: 10pt;
  letter-spacing: 1px;
  text-transform: uppercase;
  color: #0b5c8a;
  border-bottom: 1px solid #c9c9c9;
  margin: 13px 0 5px;
  padding-bottom: 2px;
  break-after: avoid;
}
h3 { font-size: 11pt; margin: 8px 0 0; break-after: avoid; }
.when { font-size: 9pt; color: #555555; font-style: italic; margin: 0 0 1px; }
p { margin: 3px 0; }
ul { margin: 2px 0 0; padding-left: 16px; }
li { margin: 1px 0; break-inside: avoid; }
article { break-inside: avoid; }
@media print {
  .page { max-width: none; margin: 0; }
}
</style>
</head>
<body>
<div class="page">
<header>
<h1>Firstname Lastname</h1>
<p class="headline">Headline: a title they have held, or a plain description of what they do</p>
<p class="contact">City, Country | Email | +00 000 000 000 | LinkedIn profile</p>
</header>
<main>
<section>
<h2>Summary</h2>
<p>Three or four sentences, from the facts only.</p>
</section>
<section>
<h2>Experience</h2>
<article>
<h3>Job title, Employer, City</h3>
<p class="when">Mar 2021 to Present</p>
<ul>
<li>Most relevant bullet first: action, what it was for, how, with a real number only if there is one.</li>
<li>Second bullet.</li>
</ul>
</article>
<article>
<h3>Earlier job title, Employer</h3>
<p class="when">2017 to 2021</p>
<ul>
<li>Bullet.</li>
</ul>
</article>
</section>
<section>
<h2>Earlier roles</h2>
<ul>
<li><strong>Job title</strong>, Employer, 2012 to 2017: one line.</li>
</ul>
</section>
<section>
<h2>Skills</h2>
<p><strong>Label:</strong> skill, skill, skill</p>
<p><strong>Languages:</strong> Spanish (native), English (B2)</p>
</section>
<section>
<h2>Education</h2>
<p>Qualification, school, year</p>
</section>
</main>
</div>
</body>
</html>
```

Notes on using it:

- The "Projects" section (`h2` with the word for projects, an `article` per project with a one-line bullet) goes between experience and skills, only when the person has projects that add evidence and the field uses them.
- Extra sections (certifications, licences, registrations, volunteering, publications) are more `section` blocks with an `h2`, in the place `cv` says for the field.
- The "Earlier roles" block takes the older or less relevant roles, one line each. Use the word for it in the CV's language (`cv`).
- The `.page` padding is the page margin in print too (the `@page` margin is zero on purpose, see above), so the saved PDF has clean margins on every page.
- To check the length, count: one full page holds roughly 55 to 60 lines of 10pt text. Aim for one full page; two only if both are full. A near-empty second page looks like a slip.
