# The Site Folder

One folder on this computer is the whole website. Every page is a plain HTML file, there is one stylesheet, and nothing has to be built or compiled. Any tool, or a person with a text editor, can open a page and change it. This page is the agreement every skill follows when it writes into the folder, including a blog skill that adds posts.

Where it lives: a folder called `site` at the top of the business folder, the folder that holds `brain/`. A site made before that, somewhere else, keeps working where it is, and moves only on the owner's yes. The path is saved in `~/.config/claude-skills/site/setup.json` under `site_folder`, so another skill can find it. Another skill may also look for `site/site.json` in the business folder.

```
<business folder>/
  CLAUDE.md           read, never rewritten by this skill
  brain/              facts.md, voice-brand.md and the rest; never inside the site, never online
  site/               the website, below
```

## What Is In It

```
site/
  index.html          the home page
  about.html          one file per page, named in small letters with dashes: our-services.html
  contact.html
  404.html            shown for any wrong address; keep it, or Cloudflare shows the home page instead
  style.css           the one stylesheet, one of three looks; colors, fonts, sizes and spacing are tokens at the top
  favicon.svg         the site icon, made from the first letter and the brand color
  robots.txt          tells search engines they may read the site
  sitemap.xml         the list of pages for search engines; check.py writes it once the web address is known
  images/             photos and the logo, small letters with dashes: front-of-shop.jpg; also social.png (the
                      share picture) and apple-touch-icon.png, made by shot.py --brand-images
  blog/               posts, if the site has a blog
    index.html        the list of posts, newest first
    first-post.html   one HTML file per post
  drafts/             never goes online: pages and posts waiting for a yes
  notes/              never goes online: interview answers, content.json (the words for the first build),
                      the old site's text, shots/ (the screenshots Claude reads)
  site.json           never goes online: the business facts and the menu
  .site/              never goes online: the publish record (what is live, approvals, history)
```

What never goes online: `drafts/`, `notes/`, `site.json`, a `brain/` folder if one is ever put inside, anything ending in `.md`, and anything whose name starts with a dot. Everything else in the folder is published as it is.

## Rules For Every Page

- A full HTML page that links `style.css`, with a `<title>`, a `<meta name="description">`, the mobile line `<meta name="viewport" content="width=device-width, initial-scale=1">`, `lang` on the `html` tag, and one `<h1>`.
- Copy the top of an existing page: the same `<head>` lines (icon, share picture, fonts, stylesheet), the same `<header>` with the business name and the same `<nav>` menu, and the same `<footer>`. The menu must match on every page, so a new page in the menu means editing the menu on every page. `check.py` points out any page whose menu differs.
- Build what is inside `<main>` from the parts the stylesheet already designs (`templates/page.html` lists them: page heading band, sections, cards, lists with checks, side by side, questions, the closing band), never bare paragraphs under a heading. `references/design-bar.md` is the bar, and `check.py` refuses a bare page.
- Colors, fonts, sizes and spacing come only from the tokens at the top of `style.css`. No fixed width wider than a phone.
- Links are relative to the page: `about.html` from the top folder, `../about.html` from inside `blog/`, and `../style.css` for the stylesheet there. A link that starts with `/` works online but breaks the preview on this computer. Only `404.html` uses `/` links, because it is shown at any address.
- Pictures go in `images/`, with `alt` text that says what is in the picture, in plain words.
- No frameworks, no build step, and no outside scripts unless the owner asks for a specific service by name.
- A fact you do not have is written as `[ASK OWNER: what you need]`. Nothing with one of these blanks can be published.

## The Facts File

`site.json` holds what every page agrees on:

```json
{
 "name": "Business name",
 "phone": "", "email": "", "address": "", "hours": "",
 "domain": "the web address once they have one, like yourbusiness.com",
 "cloudflare_project": "the site's name on Cloudflare",
 "live_url": "the address it is live at",
 "pages": [{"file": "index.html", "nav": "Home"}, {"file": "contact.html", "nav": "Contact"}],
 "blog_folder": "blog"
}
```

`pages` is the menu, in order. A page with no `nav` value is on the site but not in the menu. When facts change (new phone number, new hours), change them here and on every page that shows them.

When `brain/facts.md` is in the business folder, it is the source: `name`, `phone`, `email`, `address` and `hours` here are filled from it, and `facts_from` says so. A page states no price, claim or promise that is not in `brain/facts.md`, and `check.py` refuses a price that is not there. Page words follow `brain/voice-brand.md`. Any skill that writes into this folder, a blog skill included, follows the same two files.

## Blog Posts

A post is an HTML page in `blog/`, named for its topic in small letters with dashes, built like any other page, with `../` in front of links to the top folder. The simplest way is to copy `blog/index.html` and put the post inside its `<main class="page-narrow">`: an `<h1>`, a `<p class="post-date">` with the date, then the post's paragraphs, `<h2>` subheadings and lists. That class already styles a readable column of words in the site's look. Put the date in the post. Add a line for it at the top of the list in `blog/index.html`, between the `POSTS START` and `POSTS END` markers:

```html
<li><a href="your-post-name.html">Post Title</a> <span class="post-meta">November 13, 2026</span></li>
```

A post waiting for the owner's yes goes in `drafts/blog/` first, and moves into `blog/` only when they say yes. If the menu should show the blog, add `{"file": "blog/index.html", "nav": "Blog"}` to `pages` in `site.json` and the link to the menu on every page.

## Publishing

Nothing goes online by itself. `<python> -I <scripts>/publish.py review` lists every file that changed since the last publish, and the owner approves that exact list with a one-time code before `<python> -I <scripts>/publish.py go` sends it. Any skill that writes into the folder stops at the folder, and leaves publishing to this one.
