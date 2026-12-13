# The Content File

`notes/content.json` in the site folder holds the words for the first version of the site. You write it from the interview, `brain/facts.md` and `brain/voice-brand.md`, then `new_site.py` builds every page from it in the chosen look. It never goes online. After the first build, change the pages themselves; run `new_site.py <site folder> --rebuild` only while the site is still being shaped, because it writes the pages again from this file (it copies the old pages into `drafts/` first, and keeps photos, notes and blog posts).

**Facts come from `brain/facts.md`, never from this file.** The name, phone, email, address and hours are taken from the facts file. Every price, number, claim and trust line you put here must be in `brain/facts.md` too, word for word where it is a number. Leave a field out rather than guess: a missing line becomes an `[ASK OWNER: ...]` blank or, for the trust strip and the questions, the part is simply not shown.

Plain text only in every field: no HTML. Write it in the owner's voice.

## Fields

| Field | What It Is |
|---|---|
| `look` | `clean`, `warm` or `bold` |
| `brand_color` | Their color, like `#0e7490`, from them or their logo. Leave out for the look's default |
| `eyebrow` | The short line above the main heading: the trade and the place. "Dog grooming in Elm Falls" |
| `headline` | The main line: what they do and for whom, in one plain sentence, no more than about ten words |
| `lead` | One or two sentences under it: why people choose them, from facts |
| `area` | Where they are or where they go, short. Shown in the drawn panel and the hours section |
| `area_text` | A longer line about where they work, for the contact page. Optional |
| `description` | The line search engines show, about 150 characters, with the trade and the place |
| `title` | The home page's browser title. Leave out to use the business name |
| `primary_action` | `{"label": "Call <their number>", "href": "tel:<the same number, digits only>"}`. Leave out: the phone is used, then a booking link, then email. Use `sms:` for text, `https:` for their booking page |
| `secondary_action` | The softer button, `{"label": ..., "href": ...}`. Leave out for "See Services" |
| `booking_link` | Their own booking page, if they use one |
| `hero_photo`, `hero_photo_alt` | `images/<name>.jpg` made by `images.py add`, and what is in it. Leave out for the drawn panel |
| `hero_icon` | The icon in the drawn panel. Leave out to use the first service's icon |
| `hero_points` | Up to two short true lines shown under the buttons, like "Free written quotes" |
| `trust` | Up to five short true lines for the trust strip, each in `brain/facts.md` |
| `services_eyebrow`, `services_title`, `services_intro`, `services_more` | The services section's label, heading, one line under it, and the link to the services page |
| `services` | A list. Each: `name`, `icon`, `summary` (one line for the home page card), `text` (two sentences for the services page), `includes` (a short list), `price` (only if in `brain/facts.md`, as written there, like "$55" or "From $48") |
| `about` | `title`, `lead` (one line under the About page heading), `text` (a list of paragraphs in their words), `quote` and `quote_by` (their own words, set large when there is no photo), `photo` and `photo_alt` |
| `visit_eyebrow`, `visit_title` | The label and heading of the where and when section |
| `faq`, `faq_title` | A list of `{"q": ..., "a": ...}`, three to six, answered only from facts and the interview |
| `cta_title`, `cta_text` | The closing band: a short heading and one line |
| `contact_title`, `contact_intro` | The contact page's heading and one line under it |
| `footer_line` | One line under the name in the footer |
| `blog_title`, `blog_intro` | The blog page's heading and line, if there is a blog |
| `pages` | Which extra pages to make: `["services", "about"]` by default |
| `logo`, `logo_has_name` | `images/logo.png` or `.svg` from `images.py logo`, and `true` if the logo already spells the name |
| `schema_type` | The kind of business for search engines, like `Bakery`, `RoofingContractor`, `Dentist`. Leave out for `LocalBusiness` |

Icons drawn for this kit: `arrow`, `bolt`, `bread`, `brush`, `cake`, `calendar`, `car`, `check`, `clock`, `cup`, `drop`, `hammer`, `heart`, `home`, `leaf`, `mail`, `map`, `message`, `paw`, `people`, `phone`, `roof`, `scissors`, `shield`, `sparkle`, `star`, `tag`, `truck`, `wrench`. An unknown name shows `sparkle`.

## A Small Example

For a made-up window cleaner whose facts file lists the phone, the hours, "Since 2012", "Insured", "Front and back windows of a two story home, inside and out, frames and sills wiped, is $90", that the same two people do every visit, and that someone needs to be home only for the inside windows:

```json
{
 "look": "clean",
 "brand_color": "#1d4ed8",
 "eyebrow": "Window cleaning in Example Town",
 "headline": "Streak-free windows for homes in Example Town",
 "lead": "Inside and out, by the same two people every visit. Insured, and cleaning windows here since 2012.",
 "area": "Example Town and nearby",
 "description": "Window cleaning for homes in Example Town, inside and out. Insured, since 2012.",
 "trust": ["Cleaning windows since 2012", "Insured"],
 "services": [
  {"name": "Two Story Home", "icon": "home", "price": "$90",
   "summary": "Front and back windows, inside and out.",
   "text": "Every front and back window of a two story home, inside and out.",
   "includes": ["Inside and out", "Frames and sills wiped"]}
 ],
 "about": {"title": "Two People, Every Visit", "text": ["We started in 2012 with one ladder."]},
 "faq": [{"q": "Do I need to be home?", "a": "Only for the inside windows."}],
 "cta_title": "Book A Window Clean"
}
```
