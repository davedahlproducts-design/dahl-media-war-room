# The Design Bar

Read this before you write any page, and again before you show the owner anything. The site has to look like a real, well made local business website that the owner is proud to send to a customer. A page with a name, one grey sentence and a button has failed, even if every link works and every fact is true. Looks and honesty both matter: nothing here loosens a single rule about facts.

## Decide The Look Before Any Page

The kit has three starting looks. Each is a whole design system in `style.css`: a heading font and a body font from Google Fonts with sizes on one scale, a color palette built from the owner's brand color with every text color checked at 4.5 to 1, one spacing scale, corner shapes, button styles, card styles and section rhythm. All three style the same page markup, so the owner can switch later without losing a word.

| Look | Feel | Type |
|---|---|---|
| Clean | Light and crisp. White ground, round buttons, cards with a fine edge | Plus Jakarta Sans headings, Inter text |
| Warm | Friendly and handmade. Warm paper ground, soft serif headings, rounded shapes, gentle shadows | Fraunces headings, Nunito Sans text |
| Bold | Strong and dark. Near-black ground, tall condensed capitals, square corners, the brand color as a loud band | Barlow Condensed headings, Barlow text |

**The brand color.** Ask once, as part of interview question 7. If they have a logo, run `<python> -I <scripts>/images.py logo <site folder> <logo file>`: it saves the logo and prints its main color; confirm that color with them. No color and no logo is fine: each look has a good default. `<python> -I <scripts>/looks.py palette --look <look> --brand "<color>"` prints the palette and its contrast checks.

**The owner picks by looking, never from descriptions.** Build the site first in the look that fits what they said (a trade that wants trust and punch suits Bold, food and gifts suit Warm, most others suit Clean). Then:

1. `<python> -I <scripts>/looks.py preview <site folder>` makes their own pages in all three looks in `drafts/looks/`, plus `drafts/looks/compare.html`, the three side by side at phone size.
2. `<python> -I <scripts>/shot.py <site folder> --looks` and read the three pictures yourself first.
3. Open `compare.html` for them (`start "" "<path>"` on Windows, `open "<path>"` on a Mac) and ask one question: which one?
4. `<python> -I <scripts>/looks.py set <site folder> <look>` switches the stylesheet. Then shoot and read again.

## What A Home Page Has

In this order. `new_site.py` writes every one of these from the content file (`references/content-file.md`), so your job is the words and the checking, not the markup.

1. **The first screen.** One plain line saying what they do and for whom (the `h1`), a short line above it saying where (the eyebrow), two sentences of why, then the main action as a real filled button (call, text or book, with the number on it) and a softer second button beside it. Beside or below, their best photo, or the drawn panel: brand color shapes, a large icon of their trade, and a small card with their hours and where they are. All of it must be visible without scrolling on a laptop.
2. **The trust strip.** Up to five short lines, each one true and in `brain/facts.md`: years in business, licensed or insured if stated, their own crews, walk-ins. A review rating only if the owner gives one and says where it comes from. No facts, no strip: leave `trust` empty and the strip is not shown. Never fill it to make it look full.
3. **Services as cards.** Each with an icon, a name, one line, and the price only if `brain/facts.md` has it. Three, four or six cards look best on a laptop. The full list with what each includes goes on the Services page.
4. **About.** A heading, a few sentences in the owner's own words, and their photo, or a short quote of theirs set large on the brand color.
5. **Where, when and how.** Where they work, the hours, the phone and email, as three blocks, with a map link only for a street address.
6. **Questions and answers.** Three to six real questions customers ask, answered only from `brain/facts.md` and the interview. If you cannot answer one truthfully from those, leave it out.
7. **The closing band.** One line inviting them to get in touch, the same main action again, and a second way to reach them.
8. **The footer.** The name, a one-line description, where and when, and how to reach them.

The other pages use the same header, footer, buttons and section rhythm: a soft band at the top with the page's heading, then the content, then the closing band. Services lists each service with what is included and its price (only from `brain/facts.md`). About tells their story. Contact shows phone, email, address and hours as four clear blocks.

## The Words

- Write from the interview, `brain/facts.md` and `brain/voice-brand.md` (its rules, its never list, its openers). Short, specific, in their voice.
- The main line names the work and the customer: "Calm, careful grooming for dogs of every size", not "Welcome to our website" or "A dog groomer in a small town". Specific beats clever.
- Every sentence earns its place by saying something a customer wants to know. Cut filler like "we pride ourselves", "quality service", "look no further".
- Headings and labels in Title Case. No em or en dashes. No exclamation marks unless their voice file uses them.
- The honesty rules still win: no price, claim, number or promise that is not in `brain/facts.md`. Anything missing stays an `[ASK OWNER: ...]` blank, visible to the owner until they answer, and `check.py` blocks publishing while one remains.

## Pictures

- **Their own photos first.** Ask once, plainly: "Do you have photos of your work, your place or your team you'd like on the site? Put them in a folder and tell me which ones." Then `<python> -I <scripts>/images.py add <site folder> <the photos they named>`: it resizes each one for the web, saves it as a small JPEG in `images/` with a plain name, leaves the originals alone, and drops the camera data (so no phone location goes online). Put the best one in `hero_photo` and a second in `about.photo`, and write each alt text from what they say is in it.
- **No photos is fine.** The drawn panel, the color blocks and the kit's own line icons make the page look finished. Never an empty grey box, never a placeholder image.
- **Never** stock photos, pictures from other sites, AI pictures of people, or anything presented as their work or their team that is not. No icon font or icon library: the kit's own icons only (names in `references/content-file.md`).
- **The icon and the share picture.** `favicon.svg` is made with the site. `<python> -I <scripts>/shot.py <site folder> --brand-images` makes `images/social.png` (what shows when the site is shared) and `images/apple-touch-icon.png` from the name and the brand color.

## Phone First, Fast, And Readable By Everyone

- Right at 390 pixels wide and at 1280: no sideways scrolling, nothing cut off, buttons at least 44 pixels tall, body text 16 pixels or more, nothing under 14.
- Fast: no framework, one stylesheet, photos compressed by `images.py`, every `img` with its `width` and `height`.
- Headings in order (one `h1`, then `h2`, then `h3`), alt text on every picture, a visible focus ring, color contrast at AA (4.5 to 1; the palette is built to it, so keep to the tokens).
- Still a plain folder: pages as files and one stylesheet. Change colors and sizes only through the tokens at the top of `style.css`, never one-off values.

## Keep Your Notes Off The Page

The page holds only what a customer should read. No instructions, no "your text here", no test lines, no notes to the owner. Everything you want to tell the owner goes in chat.

## Look At It

Never show the owner a page you have not looked at, and never say it looks good without having seen it.

1. After building, and after every change: `<python> -I <scripts>/shot.py <site folder>`. It takes full-page pictures of every page at 390 and 1280 pixels wide into `notes/shots/`, cuts long pages into parts, and measures what code can see: sideways scrolling, small tap targets, small text, low contrast, broken pictures, the number of main headings, fonts that did not load.
2. Fix everything it measured wrong.
3. Open every picture with your Read tool (the parts for long pages) and answer every question in the checklist below as a demanding designer would. Any "no" is a fix.
4. Fix, shoot again, read again. At least two full rounds before the owner sees the site for the first time; the first version is never the one to show.
5. Then open `index.html` for them and say in one or two lines what you changed after looking.

If `shot.py` says no browser was found, say so plainly to the owner, then do the written check: read each page's HTML and `style.css` against the same checklist and answer every question from the code.

`check.py` also lints the layout: a missing mobile line, a fixed width wider than a phone, a page with only a heading and a sentence, a stylesheet without the design tokens or below 4.5 to 1 contrast, pictures without alt text or size, headings out of order, a missing icon or share picture. A clean `check.py` and a clean `shot.py` are not a pass. Only your reading of the pictures is.

## The Checklist

Answer each one yes or no, for every page, at both widths.

1. In the first screen, without scrolling, can you tell what they do, for whom, and where, from one plain line?
2. Is the main action (call, text or book) a filled button in the first screen, with a softer second action next to it?
3. Is there only one loud thing in each part of the page, with nothing competing with the main action?
4. When you squint, is there one clear first thing, a clear second, and everything else quiet?
5. Is every line of words specific to this business, from the interview or `brain/facts.md`, with no placeholder line, no filler, no made-up number and no price that `brain/facts.md` lacks?
6. Is every section full and finished: no empty grey box, no lone heading, no awkward gap, no orphan card alone on a row?
7. Are the services clear cards with a name, a line, and a price only where `brain/facts.md` has one?
8. Is the type on one scale: a confident main heading, clear section headings, and body text that is easy to read?
9. Is the spacing even: the same rhythm between sections, related things close together, nothing cramped and nothing floating?
10. Is every piece of text easy to read against its background, with the colors from the chosen look and the brand color only?
11. At 390 wide, is nothing cut off or sideways, are buttons big enough to tap, and can the menu be reached?
12. At 1280 wide, does the content sit in a centered column with comfortable line lengths and no stretched or empty areas?
13. Are the pictures their own (sharp, well cropped) or the drawn color panel, and never a stock person, a fake photo or a broken image?
14. Does every page look like the same site: the same header, menu, buttons, footer and section rhythm?
15. Apart from `[ASK OWNER: ...]` blanks you have already listed for the owner, is the page free of notes, instructions and test text?
16. Would the owner be proud to send this link to a customer today? If you hesitate, the answer is no.
