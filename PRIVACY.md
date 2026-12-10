# Privacy

lucky-break is a set of files and instructions that run inside your own Claude session. It is not a service.

- **The author and the kit collect nothing.** There is no server, no analytics and no telemetry.
- **Your data stays with you.** It is saved in the folder you opened in Claude (the ready-made folder from `job-search.zip`, or the plugin route) or in your own GitHub repository (template route), in `me/` and `jobs/`. On the ready-made folder and plugin routes your data stays in that folder.
- **Claude processes what you share.** Anthropic's Claude reads your files and your messages during the session, under your own agreement with Anthropic. See https://www.anthropic.com/legal/privacy .
- **Web search and browser tools.** If your Claude has them, it may use them to fetch job postings and company pages.
- **Template route.** Your data is stored in your GitHub repository, which must be private. Claude checks this before it saves your work there. If it cannot confirm that the repository is private, it does not push.
- **Start-up note.** At the start of each chat the plugin prints one fixed note (a plain `echo`: no program, no network) that tells Claude what an empty folder or a job-search folder means; it contains no personal data and sends nothing anywhere.
- **No automatic backup** on the ready-made folder and plugin routes: copy your folder somewhere safe now and then.

## Deleting everything

Delete the folder (ready-made folder or plugin route) or the repository (template route). The kit keeps no other copy. Anything you shared in a Claude session is covered by Anthropic's own policies and settings.

## Contact

Open an issue at https://github.com/EdgarBarrantes/lucky-break/issues . Issues are public: do not include personal data.
