# Access To Their Site, By Platform

Optional. The check, the report and the rebuilt site in a folder never need it. Access is only for putting the rebuild onto their real site, and every change still needs the owner's yes. Ask what the site runs on; the crawl's `platform_guess` gives a first guess. Save the answer with `setup_state.py platform <name> [--path <folder>]`.

There are always two routes. Say both, plainly, and let them choose:

- **Replace the old site with the rebuilt one.** Works for every platform. The rebuilt folder goes online on free hosting (Cloudflare Pages, `references/cloudflare-setup.md`), each version approved by the owner, and their domain is pointed at it when they are happy (section E there). Their old site keeps running until then, and the `_redirects` file sends every old address to its new page. This is the full rebuild.
- **Keep their platform and fix it in place.** The changes from the report go into their existing site one approved change at a time, by the route for that platform below. Builders like Squarespace and Wix have no way for Claude to edit them, so there Claude prepares each change and walks them through the clicks.

Checked December 7, 2026:
- WordPress application passwords: https://developer.wordpress.org/advanced-administration/security/application-passwords/
- GitHub Desktop, committing and pushing: GitHub's help pages "Committing and reviewing changes to your project in GitHub Desktop" and "Pushing changes to GitHub from GitHub Desktop", at https://docs.github.com/en/desktop
- Cloudflare Pages redirects file: https://developers.cloudflare.com/pages/configuration/redirects/ (up to 2,000 fixed redirects)
- Builders: see `references/builder-clicks.md`

## A Folder Or A Git Repo On This Computer

Nothing to set up: they tell you where the folder is. Prove it by finding the home page file and saying which file you found.

- **The rebuild into the folder:** `swap.py plan --site <their folder>` lists every file it would add or replace. Show each change, record each yes with `swap.py approve`, then `swap.py apply`. It backs up every file it replaces, never deletes an old page, and never commits or pushes.
- **Single fixes (a title, a summary, a new page):** `apply.py folder`, as in the rebuild section of SKILL.md.
- **Publishing a Git repo** is the owner's step, because pushing is what puts it live on most hosts. If they use GitHub Desktop: open it, check the changed files in the **Changes** tab, type a short summary such as `Rebuild to Google's current rules` in the **Summary** box, click **Commit to** their branch, then **Push origin** in the bar at the top. If they use the command line, give them the lines (`git add -A`, `git commit -m "..."`, `git push`) to run themselves with `!` in front. Wait for done, then re-read the live site with `crawl.py` to prove the change is live.

## A Static Host (Cloudflare Pages, Netlify, Or Files Uploaded To A Web Host)

If the site's files are on this computer, use the folder route above, then publish the way they always do. If it is already on Cloudflare Pages, `publish.py` publishes the rebuilt folder after the owner's own approval code (`references/cloudflare-setup.md` sections B to D). For any other host, `publish.py zip --site <rebuilt folder>` makes the upload file, and you walk them through their host's upload page, looking up its current help page if you do not know it. The `_redirects` file works on Cloudflare Pages and Netlify; on other hosts, give them the same list to set up as redirects.

## WordPress

One step per message. Wait for "done". The site must be on https.

1. Log in to their WordPress dashboard. It is usually their site address plus `/wp-admin`.
2. Make a separate user just for this. In the left menu click **Users**, then **Add New**. Give it a username and an email, set the role to **Editor**, and save. An Editor can change pages and cannot change the site's setup. Never use their own login or their normal password, and do not make this on an administrator. If they would rather not add a user, use the paste route in `references/builder-clicks.md`.
3. Open that user's profile: **Users**, then **All Users**, then **Edit** on that user.
4. Scroll down to **Application Passwords**. If there is no such section, the site may not be on https, or a security plugin or the host has turned it off. Say so, and offer the paste route.
5. In the **New Application Password Name** box, type `Claude`, and click **Add New Application Password**. WordPress shows a password made of groups of letters, once only. This is not their login password, and they can revoke it from this same section at any time.
6. Run `setup_state.py keys-file` and give them the line it prints to open the file. They remove the `#` from the three WordPress lines, fill them in and save. Not in the chat. If it landed in the chat, tell them to revoke it in step 5 and make a new one.
7. Prove it, which only reads: `apply.py check-wp`. It says who it signed in as and that this user can edit pages. If it warns that this is an administrator, go back to step 2.

What this gets them: page titles changed after the owner's own approval code, and each rebuilt page created as a **draft** they preview and publish themselves (**Pages**, open the draft, **Preview**, then **Publish**). WordPress has no description box by itself; plugins like Yoast add one and usually do not let outside tools write to it, so descriptions often come back as text to paste. The script reads every change back, so it never reports a change that did not stick. Theme code (speed, old scripts, phone layout) lives in the theme, which this skill does not edit on a live WordPress site: for that, the replace route or their web developer.

## Webflow, Shopify, Squarespace, Wix And Other Builders

Nothing to set up. `apply.py paste` writes every approved change ready to paste, and `references/builder-clicks.md` has the clicks for each builder. One change per message, wait for "done", then re-read that page with `crawl.py <page address> --max-pages 1 --no-code --out web-work/recheck.json` to prove it landed. Speed, phone layout and old code on these builders come from the builder's own template: say so plainly, and offer the replace route if those are the problems that matter.
