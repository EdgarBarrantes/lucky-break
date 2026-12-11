# lucky-break

A job-search helper that Claude does with you, made for people who are not programmers: any job, any field.

To add it in Claude Code (version 2.1.275 or later), type:

```
/plugin install lucky-break --marketplace EdgarBarrantes/lucky-break
```

It works two ways. With a folder (a paid Claude plan; nothing to keep track of): open a folder in Claude and say "help me find a job". In ordinary Claude chat: Anthropic's documentation says plugins are available in chat on the free plan, so add this plugin there and say it in a chat; this has not yet been tried on a real free account. Then you keep one file, `my-job-search.md`, that Claude hands you at the end, and you attach it next time. The chat way is new and has only been tested by simulation, not yet in the real Claude apps. Claude asks about your work in a short chat, then writes a CV and cover letters made for each job, keeps a list of your applications and of openings, helps you find new openings and prepares you for interviews. It talks to you in the language you write in, and writes your CV in English, Spanish, French, German, Italian, Portuguese or Dutch. It uses only facts you gave it.

With a folder, Claude only reads and writes files in it, nothing else on your computer. In chat, to get your CV as a file, switch on "Code execution and file creation" in Settings, Capabilities. Your CV is a file that opens in your browser, and you save it as a PDF from there (Ctrl+P, or Cmd+P on a Mac, then "Save as PDF"; if the page shows a date or a file name at the top or bottom, untick "Headers and footers" in the print window). Where Claude has a browser tool it can fill in an application form up to the Submit button; otherwise it gives you the answers ready to paste. Claude never presses Submit or sends anything for you.

Free and open source (MIT). More: https://github.com/EdgarBarrantes/lucky-break
