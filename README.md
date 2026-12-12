# lucky-break

English | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md)

A job-search helper that Claude runs for you. It is made for people who are not programmers: any job, any field.

I built this during a search and it helped me get offers in the current market. I hope it brings you luck too. :)

Website: [edgarbarrantes.github.io/lucky-break](https://edgarbarrantes.github.io/lucky-break/)

## Start

You need Claude and about 30 minutes. It works two ways.

**With a folder** (needs a paid Claude plan; nothing to keep track of):

1. **Add the plugin.** In the Claude app: **Customize**, **Plugins**, **Add**, **Add marketplace**, type `EdgarBarrantes/lucky-break`, then **Install** next to lucky-break. In Claude Code, type this (version 2.1.275 or later):

   ```
   /plugin install lucky-break --marketplace EdgarBarrantes/lucky-break
   ```
2. **Open a folder.** An empty folder is best, for example a new one called `job-search` on your Desktop. In the Claude app, click the **Code** tab and choose it.
3. **Say "help me find a job"**, in your own language.

**In ordinary Claude chat** (new): Anthropic's documentation says plugins are available in chat on the free plan. Upload [lucky-break-plugin.zip](https://github.com/EdgarBarrantes/lucky-break/releases/latest/download/lucky-break-plugin.zip) under **Customize**, **Plugins** (or add the plugin as above). This has not yet been tried on a real free account, and the chat way is tested only by simulation. Then say "help me find a job". You keep one file, `my-job-search.txt`: Claude hands it over at the end, you attach it next time. For your CV as a file, switch on "Code execution and file creation" in Settings, Capabilities.

Or a ready-made folder: [job-search.zip](https://github.com/EdgarBarrantes/lucky-break/releases/latest/download/job-search.zip).

## Good to know

- Nothing is installed on your computer. Your CV is a file that opens in your browser: you save it as a PDF there (Ctrl+P, or Cmd+P on a Mac, then "Save as PDF").
- Claude never presses Submit or sends anything for you, and it is told never to invent anything on your CV. Still, read what it writes.
- Your data stays in your folder, or in the file you keep and your Claude chat history (Anthropic's terms). More in [PRIVACY.md](PRIVACY.md).
- It is free and open source ([MIT](LICENSE)).

## Help

Questions or problems: the [issues page](https://github.com/EdgarBarrantes/lucky-break/issues). It is public, so do not paste personal data.

How it is built, contributing: [.github/CONTRIBUTING.md](.github/CONTRIBUTING.md)
