# Letter template (one page, one HTML file)

Write each cover letter as one HTML file in `jobs/letters/` (in chat mode, a file with the same name), named `Firstname_Lastname_<Word>_Company.html` (plain ASCII letters only; the name inside the letter keeps its accents), where the word is "letter" in the posting's language: `Letter`, `Carta`, `Lettre`, `Anschreiben`, `Lettera`, `Brief`. The text follows `letters.md`. Same rules as the CV template: system fonts, no images, no scripts, no external files, no em or en dashes, `&` escaped, `lang` set, `@page` size A4 or Letter, `<title>` is exactly the file name without `.html`. Keep `@page { margin: 0 }` and the margins as padding on the `.page` wrapper, so the browser has no room to print its own date, title or file path on the PDF.

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Firstname_Lastname_Letter_Company</title>
<style>
@page { size: A4; margin: 0; }
html { background: #ffffff; }
body {
  margin: 0;
  font-family: Arial, Helvetica, "Segoe UI", sans-serif;
  font-size: 11pt;
  line-height: 1.45;
  color: #1a1a1a;
}
.page {
  box-sizing: border-box;
  max-width: 210mm;
  margin: 0 auto;
  padding: 22mm 24mm 20mm 24mm;
  box-decoration-break: clone;
  -webkit-box-decoration-break: clone;
}
.name { font-size: 13pt; font-weight: bold; margin: 0; }
.contact { font-size: 9.5pt; color: #444444; margin: 0 0 14px; }
p { margin: 0 0 10px; }
.block { margin: 0 0 12px; }
.subject { font-weight: bold; }
@media print {
  .page { max-width: none; margin: 0; }
}
</style>
</head>
<body>
<div class="page">
<p class="name">Firstname Lastname</p>
<p class="contact">City | name@example.com | +00 000 000 000</p>
<p class="block">Recipient name, when known<br>Company<br>Address</p>
<p>City, date</p>
<p class="subject">Subject line</p>
<p>Greeting,</p>
<p>First paragraph: why this company specifically.</p>
<p>Second paragraph: one true story that shows the skill the role needs, with its outcome.</p>
<p>Third paragraph: availability, location and right to work in a line.</p>
<p>Closing,<br>Firstname Lastname</p>
</div>
</body>
</html>
```

The date: leave it for the person to fill in (write only the city and a comma) unless they gave today's date.

Lines of the recipient block and the closing stay together in one paragraph with line breaks. Leave out the recipient block when no name or address is known (French and German letters want it when it is known).
