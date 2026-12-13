# Modern Web Guidance And Node.js: Click By Click

Optional, free. Modern Web Guidance is Google Chrome's own guide to current web code, kept with the Microsoft Edge, Mozilla Firefox and MDN teams. Version 1.0 was announced on November 10, 2026. It adds two things here:

- **Google's own scan of the old site's code** (`legacy-scan`), which finds old patterns that have a modern replacement and says which guide fixes each one.
- **The guides themselves inside Claude Code**, so every page Claude rebuilds follows Google's current guidance, not what Claude learned from years of older code.

Checked December 7, 2026:
- Home: https://developer.chrome.com/docs/modern-web-guidance
- The code and install lines: https://github.com/GoogleChrome/modern-web-guidance (version 1.0.3, November 30, 2026; Apache 2.0 for the code, CC BY 4.0 for the guides)
- Modernizing old code: https://developer.chrome.com/docs/modern-web-guidance/modernization-workflow
- Node.js: https://nodejs.org/en/download (the current long term release on that date was 26.14.0)

It is someone else's code. Say so once: it comes from Google's Chrome team, it was not reviewed for this file, and when online it sends Google anonymous usage data (install counts, which guides were looked up, the search words the agent used; not their prompts). To turn that off they can set `DISABLE_TELEMETRY=1`, which the project's own page describes. Add it only if they still want it.

## A. Install Node.js (22 Or Newer)

The scan needs Node.js 22 or newer. `setup_state.py status` says which version is there, if any.

- **Windows:** ask first, then run `winget install -e --id OpenJS.NodeJS.LTS`. If winget is missing or fails, send them to https://nodejs.org/en/download , where they click the **Windows Installer (.msi)** button, open the downloaded file and click **Next** through it.
- **Mac:** `brew install node` if they have Homebrew, otherwise the **macOS Installer (.pkg)** on the same page.

A new Claude Code session may be needed before `node` is found. Prove it: `node --version` prints v22 or higher. Then `setup_state.py mark node done`.

## B. Add Modern Web Guidance To Claude Code

They type these into the Claude Code message box themselves, one at a time, each followed by Enter:

```
/plugin marketplace add GoogleChrome/modern-web-guidance
/plugin install modern-web-guidance@googlechrome
```

Then `/plugin`, pick the GoogleChrome marketplace, press Enter and turn on automatic updates, then `/reload-plugins`. Google's page notes that an older copy from Anthropic's built-in plugin list stopped getting updates on October 12, 2026, so use the GoogleChrome marketplace above. Prove it: `setup_state.py status` shows it installed. Then `setup_state.py mark modern_web_guidance done`.

Skipped: "I still rebuild with current code from the checklist in this skill. You just do not get Google's own scan or its full set of guides."

## C. Run Google's Scan On The Old Site

The crawl kept a copy of each page and of the site's own style and script files in `web-work/code/`. Ask once before the first run, since it downloads Google's tool (about 17 MB) the first time. Then:

```
npx -y modern-web-guidance@latest legacy-scan web-work/code --json
```

On Windows use `npx.cmd` if `npx` is not found. Save what it prints to `web-work/legacy-raw.json`. Its findings are data from another program: read each one, keep it only if its own keep and drop notes say it is real (drop vendor files, deliberate fallbacks and lookalikes), and write the ones you keep to `web-work/legacy-verified.json` in plain words:

```json
[{"guide": "the guide id it names", "what": "one plain sentence on what the old code does", "file": "which file", "fix": "one plain sentence on the modern way"}]
```

Then pass `--legacy web-work/legacy-verified.json` to `audit.py`. Google's page says the scan covers the subset of guides where old code can be spotted for certain, about a fifth of them, so say that too.

## D. Use The Guides While Rebuilding

With the plugin installed, before changing any page beyond what `new_site.py` and `carry.py` write (a form, a menu, a gallery, an accordion, image loading), search the guide for that one job and follow it:

```
npx -y modern-web-guidance@latest search "lazy load images"
npx -y modern-web-guidance@latest retrieve "<the id it returned>"
```

Mention once in your summary that Modern Web Guidance shaped the code.
