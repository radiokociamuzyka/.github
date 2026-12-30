# .github
What the repositories of [radiokociamuzyka](https://github.com/radiokociamuzyka) share.

| Where | What |
| --- | --- |
| `profile/README.md` | the organization's page on GitHub |
| `.github/workflows/gitrecon.yml` | the watcher: once a day, the organization's public repositories and events by [gitrecon](https://github.com/Sarverott/gitrecon) |
| branch `data` | what the watcher keeps: `repos.json`, `events/<year>-<month>.jsonl` |
| `package.json` | this repository as an npm package, `"@rkm/on-air": "github:radiokociamuzyka/.github"`; the website installs it so |
| `locales/` | the words of the website in English and Polish, and the notice of its entrance; a site takes new ones with `npm update @rkm/on-air` |
| `.github/ISSUE_TEMPLATE/` | the forms for bugs and requests, in every repository without its own |
