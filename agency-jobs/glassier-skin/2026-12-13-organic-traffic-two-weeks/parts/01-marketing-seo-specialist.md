# Part 01: On-site search plan (Marketing SEO Specialist)

Job: organic traffic to myglassierskin.com, Dec 14 to Dec 27, 2026.

## Summary

The site is not being found because of plumbing, not because of content volume: the home page has no real title or description, the product page has no Product markup despite a 621-review widget, 12 pages have no links pointing at them, the menu hides the Journal, and one product URL is a 404 linked from three pages. This part gives the exact fix list in order (ten titles and descriptions sized to survive the theme's 16-character " – GLASSIER SKIN" suffix, a menu and internal-link map that leaves no page orphaned, the 404 redirect, a keep/rewrite/redirect decision for each of the seven short June articles, and ready-to-paste Product/Offer JSON-LD, with the rating held back until the reviews are documented), then a keyword map of brand, long-tail, comparison and question searches a near-zero-authority site can realistically compete for, and outlines for my own articles with title, H1 and internal links (round one planned six of them for Dec 15 to Dec 26; as of round three they are January work). Nothing here promises a ranking: Google usually needs weeks to pick up changes, so the realistic two-week result is that the brand name starts returning the site, the fixed pages become eligible to be listed, and the six articles are indexed and waiting for the off-site signals the rest of the team is building. Round two changed four things. The June article and draft URLs are now confirmed by the coordinator, so section 1.5 names which draft replaces which article and also resolves two overlaps round one could not see (a November PDRN explainer and a third founder story). The JSON-LD uses the confirmed $79.99 single-bottle price, carries no compare-at price, and no longer states a peptide count. A new section 4 covers the owner's city and microneedling direction: a non-doorway metro page for the San Francisco Bay Area (with the test any further metro page must pass), one cautious serum-versus-clinic-treatment article, the search spec for the city data story, and five new keyword rows. And the six-article schedule is re-cut around what the Content Creator already wrote and what is blocked on owner facts: three of my round-one articles move to January so the window still holds six pieces, not eight. Round three applied the Reality Checker's fixes (part 07), and where this file and that one differ on dates, part 07 section 2 is the schedule. "1% PDRN (10,000 ppm)" is held out of every title, description and the JSON-LD until the manufacturer answers in writing ("gate 1"). "Results" is out of the menu, no link is added to `/pages/real-results`, and the JSON-LD carries no rating until the owner documents the reviews. The peptide claim is "10 peptides" everywhere (owner decision: Tripeptide-1 appears plain and copper-bound and is counted once). The micro-stamp is out of all copy including alt text. No FAQPage block goes on the product page. In the window, this part now covers the plumbing (Dec 14 to 16) and supports the two articles the Content Creator wrote (Dec 17 and Dec 22); all six of my own articles, article M, the Bay Area page and the PDRN Index are January work, and only one metro page is proposed, with no advance approval of more. Limits that remain: I still cannot open the live site from this session (URLs come from the coordinator, the brief and the Dec 13 audit), I have not read the body of any article, and there is no Search Console data, so every difficulty and volume figure is my estimate.

## What I could and could not verify

- Read: the brief and the audit (`web-report.md` and `web-report.html`), which list the affected URLs.
- Round two: the coordinator confirmed the 27 published journal handles, the seven June articles by publish date, the three draft handles, and the live prices (`round2.md`). Those are used as given.
- Not read: the live site and the body text of any article or draft. Merge decisions in 1.5 are made from handles, dates and the brief's description of the content; whoever does the merge should read both versions first. Before pasting anything, confirm each current title and the theme's title code.
- Still unsettled, per the coordinator, and blocking parts of this plan: what "1% PDRN (10,000 ppm)" refers to, whether the 621 reviews are genuine on-site reviews (the store shows 3 orders in 90 days), and what the micro-stamp is. Wherever one of these blocks a step, it is marked "gated". The peptide count is settled by the owner: "10 peptides" (the label lists eleven names because Tripeptide-1 appears both plain and as Copper Tripeptide-1, counted once).
- The body copy of the nine live pages this plan points more visitors at (the four "7 reasons" pages, ingredient report, real results, about, routine guide, product page) has not been read by anyone on the team. Part 07 adds a claims read of those nine on Dec 16, before the new links and menu send people to them. I agree, and the three drafts need the same read before they are pasted or published.
- No Search Console yet. The cannibalization check below is the sitemap-and-intent method (which page should win each search), not a query report. Re-run it with real data about four weeks after Search Console is connected.
- Competitor facts conflict between sources. One 2026 roundup (EvenSkyn, which sells its own PDRN device) says Medicube and Anua state no PDRN amount on their US listings; a BestReviews-syndicated page credits Medicube's serum with 10,000 ppm. Every comparison figure in a new article must be re-read on the brand's own listing on the day of publishing and dated.

---

## 1. Fix list, in order

| # | Fix | Where in Shopify | Time (estimate) |
|---|-----|------------------|-----------------|
| 1 | Connect Google Search Console and Bing Webmaster Tools, submit `/sitemap.xml` | External, free | 30 min |
| 2 | Add the 404 redirect and fix the three links that point at it | Content > Menus > URL redirects (or Online Store > Navigation, depending on admin version) | 15 min |
| 3 | Home page title and description | Online Store > Preferences | 5 min |
| 4 | Product page title, description, image alt text, JSON-LD | Product > Search engine listing; theme code or a Custom Liquid block | 60 min |
| 5 | Main menu and footer menu | Content > Menus | 20 min |
| 6 | Titles and descriptions for the other 8 pages | Each page or blog > Search engine listing | 30 min |
| 7 | One main heading (H1) on the 12 pages with two | Page and article editors | 60 min |
| 8 | June articles and drafts, as in 1.5, each draft after a claims read | Blog posts | 2 to 3 hours |
| 9 | Clean up `/blogs/news`, `/collections/frontpage`, `/collections/the-glass-skin-routine` | Blogs, Collections | 20 min |
| 10 | Shorten the remaining 20 or so long article titles using the 43-character rule. January: part 07 cuts this from the window | Each article > Search engine listing | 45 min |
| 11 | Ask Google to index the home page, product page and each new article | Search Console > URL inspection | 2 min each |

### 1.1 The " – GLASSIER SKIN" suffix: how to handle it

The suffix is 16 characters (space, en dash, space, 13 letters). To stay under 60 characters in total, **every SEO title typed into Shopify must be 43 characters or fewer.** All titles below are written to that limit, so no theme edit is needed.

Rules that follow from it:

1. Do not type "Glassier Skin" in a title. The theme adds the brand already. Most themes skip the suffix only when the title contains the shop name spelled exactly as in settings ("GLASSIER SKIN", capitals), so "Glassier Skin Serum" would come out as "Glassier Skin Serum – GLASSIER SKIN".
2. Keep the suffix. For a site with no authority, the brand name in every title is the cheapest help toward being found for its own name, which is the first search it can realistically win.
3. Optional, needs the owner's yes, $0: a one-line theme edit so the suffix reads " | Glassier Skin" instead of capitals. Same length, calmer in results. In `layout/theme.liquid`, the `<title>` line usually ends with `&ndash; {{ shop.name }}`; replace `{{ shop.name }}` with the literal text `Glassier Skin` and `&ndash;` with `|`. Duplicate the theme first. I have not seen this theme's code, so confirm the line exists before editing. If the product page is built in a page builder, check its title output separately.

### 1.2 Titles and meta descriptions (paste as written)

Character counts are mine, counted by hand. "Total" is typed title plus the 16-character suffix.

**Gate 1 applies to this whole section.** Until the manufacturer says in writing what "1% PDRN (10,000 ppm)" refers to, no title or description below states the figure. The versions to add back after the answer are given where they differ.

**Home: `/`** (owns: the brand name, "one serum 3-step routine")
- Title (38, total 54): `Korean PDRN Serum for a 3-Step Routine`
- Description (150): `Glassier Skin is one Korean-made salmon DNA PDRN serum: 100 mL, no added fragrance, 10 peptides. A simple 3-step routine. 90-day money-back guarantee.`
- If the home title field in Preferences shows without the suffix on the live page, use instead: `Glassier Skin | Korean PDRN Serum, 3-Step Routine` (49).

**Product: `/products/glassier-skin-serum-korean-glass-skin-formula`** (owns: "salmon DNA PDRN serum", "PDRN serum 100 mL", "buy")
- Title (42, total 58): `Salmon DNA PDRN Serum, 100 mL, Korean-Made`
- Description (127): `Salmon DNA PDRN serum with niacinamide and 10 peptides. 100 mL, no added fragrance, free shipping, 90-day money-back guarantee.`
- After gate 1 is cleared, and only if the answer supports it: title `Salmon DNA PDRN Serum, 1% PDRN, 100 mL` (38) and the description with "1% PDRN (10,000 ppm)," added after "serum with".
- Do not add an FAQPage markup block to this page. Visible questions and answers are fine; Google's FAQ guidelines exclude advertising use, and questions about price, where to buy and the guarantee are that.
- Keep the URL handle as it is. Do not rename it.

**Journal index: `/blogs/journal`**
- Title (42, total 58): `Skincare Journal: PDRN and Simple Routines`
- Description (138): `Plain-language guides to PDRN, niacinamide, retinol and short Korean routines. How to use a serum, what to pair it with, and what to skip.`
- Also replace the "click here" style link text the audit found on this page with the name of the page it leads to.

**About: `/pages/about`** (owns: "who makes Glassier Skin", founders)
- Title (39, total 55): `About Us: Founders Dave and Nicole Dahl`
- Description (154): `Glassier Skin was started by Dave and Nicole Dahl in Canada to sell one Korean-made PDRN serum instead of a 14-bottle shelf. Read why and how to reach us.`
- Owner to confirm "in Canada" is how they want it said.

**PDRN ingredient report: `/pages/pdrn-ingredient-report`** (owns: what is in this bottle. After gate 1, also "1% PDRN serum")
- Title (43, total 59): `PDRN Ingredient Report: What's in Our Serum`. The Reality Checker's wording was "What Is in Our Serum", which is 44 characters and 60 with the suffix; the contraction keeps it under 60. The report is about this bottle; the Content Creator's label guide is about reading any label.
- Description (144): `What PDRN is, where salmon DNA comes in, and what else is in our serum. A plain ingredient report, with the limits of what a cosmetic can claim.`
- After gate 1: title `PDRN Ingredient Report: Our 1% PDRN Serum` (41).

**Routine guide: `/pages/routine-guide`** (owns: "how to use" this serum. It must not compete with the article `/blogs/journal/3-step-korean-skincare-routine`, which owns "3 step Korean skincare routine")
- Title (42, total 58): `How to Use the Serum: Cleanse, Treat, Seal`
- Description (149): `How to use Glassier Skin serum in three steps: cleanse, treat, seal. How much to apply, morning and night order, and what to put on before and after.`
- The micro-stamp is left out of this description (round one mentioned it) until the owner says what it is and whether it pierces skin.

**Busy moms: `/pages/busy-moms`**
- Title (38, total 54): `7 Reasons Busy Moms Use One PDRN Serum`
- Description (150): `Seven reasons busy moms pick a one-serum routine: three steps, one 100 mL bottle, no added fragrance, free shipping and a 90-day money-back guarantee.`

**Women in their 40s: `/pages/women-in-their-40s`** (commercial page. The Content Creator's article at `/blogs/journal/korean-skincare-routine-after-40` owns the informational search, so this title leaves "routine after 40" and "PDRN after 40" alone)
- Title (42, total 58): `7 Reasons Women in Their 40s Use One Serum`
- Description (154): `Seven reasons women in their 40s choose one Korean serum with PDRN, niacinamide and 10 peptides to hydrate and improve the look of skin. 90-day guarantee.`

**Sensitive skin: `/pages/sensitive-skin`** (owns: "PDRN serum no fragrance", "simple serum sensitive skin")
- Title (39, total 55): `One Serum for Sensitive Skin: 7 Reasons`
- Description (155): `Seven things sensitive-skin shoppers ask before trying a new serum: no added fragrance, the full ingredient list, patch-test advice and a 90-day guarantee.`
- The page must then actually show the full ingredient list and a patch-test line. Say "no added fragrance", not "fragrance-free" or "hypoallergenic", unless the manufacturer documents those.

**Busy professionals: `/pages/busy-professionals`**
- Title (42, total 58): `7 Reasons Busy Professionals Use One Serum`
- Description (158): `Seven reasons busy professionals swap a crowded shelf for one serum: a 3-step routine, one 100 mL bottle, no added fragrance, free shipping, 90-day guarantee.`

Every description above uses only facts from the brief and stays on the cosmetic side (hydrates, look of skin). None repeats the home page lines flagged in the brief ("repairs", "rebuilds", "clinically studied", "8 forms of hyaluronic acid", "replaces your entire routine").

### 1.3 Menu and internal links (so no page is orphaned)

**Main menu (replace Home, Contact):**

| Label | Links to |
|-------|----------|
| Shop the Serum | `/products/glassier-skin-serum-korean-glass-skin-formula` |
| How to Use | `/pages/routine-guide` |
| PDRN Report | `/pages/pdrn-ingredient-report` |
| Journal | `/blogs/journal` |
| About | `/pages/about` |
| Contact | `/pages/contact` |

The logo already links home, so "Home" can go. The label is "PDRN Report", not "What Is PDRN", because the November article owns the definition and this page is the report on this bottle.

**"Results" is left out, and no new link goes to `/pages/real-results`.** Until the owner has checked in Judge.me how each of the 621 reviews arrived, the plan must not send more people to that page. This knowingly leaves `/pages/real-results` with no inbound links for now. If the reviews are documented, add "Results" between Journal and About and a "customer results" link near the reviews on the product page. If they cannot be documented, the count comes down and the page is reworked or unpublished.

**Footer menu, column "Who it is for":**
- Busy moms: `/pages/busy-moms`
- Women in their 40s: `/pages/women-in-their-40s`
- Sensitive skin: `/pages/sensitive-skin`
- Busy professionals: `/pages/busy-professionals`

**Footer menu, column "Help":** Contact, Shipping policy, Refund policy, `/pages/data-sharing-opt-out` (label "Your privacy choices").

**In-content links to add** (link words in quotes; these give each page a second, contextual link beyond the menu):

| From | To | Link words |
|------|----|-----------|
| Home, under the hero | `/pages/pdrn-ingredient-report` | "PDRN ingredient report" |
| Home, routine section | `/pages/routine-guide` | "how to use it in three steps" |
| Home, bottom | `/blogs/journal` | "read the skincare journal" |
| Product page, description | `/pages/pdrn-ingredient-report` | "PDRN ingredient report" |
| Product page, description | `/pages/routine-guide` | "how to use the serum" |
| Product page, "Who it is for" line | the four "7 reasons" pages | "busy moms", "women in their 40s", "sensitive skin", "busy professionals" |
| `/pages/about` | `/blogs/journal/why-we-built-glassier-skin` | "the longer founder story" |
| `/pages/routine-guide` | `/blogs/journal/3-step-korean-skincare-routine` | "the 3-step Korean routine explained" |
| `/pages/pdrn-ingredient-report` | `/blogs/journal/salmon-dna-for-your-face-what-pdrn-really-does-and-what-it-cant` and `/blogs/journal/how-to-use-pdrn-serum-and-what-to-pair-it-with` | "what salmon DNA PDRN is", "how to use a PDRN serum" |
| Footer, new column "Guides" | `/pages/glassier-skin-facts` (the AI Citation Strategist's fact sheet), and from section 4 once live: the Bay Area page, the serum-versus-clinic article, the PDRN Index. Also the PR Manager's `/pages/press` when it exists | "Brand facts", "PDRN treatments in the Bay Area", "serum vs clinic treatments", "PDRN Index", "Press" |
| Every journal article, once in the body and once at the end | product page | "Glassier Skin Salmon DNA PDRN Serum" (vary with "salmon DNA PDRN serum, 100 mL"; no "1%" in link words until gate 1 is cleared) |
| Every PDRN article | `/pages/pdrn-ingredient-report` | "PDRN ingredient report" |
| Every routine article | `/pages/routine-guide` | "how to use the serum" |
| `/blogs/journal/skincare-routine-by-skin-type` | `/pages/sensitive-skin` | "a simple routine for sensitive skin" |
| Each "7 reasons" page | product page and `/pages/routine-guide` | "see the serum", "how to use it" |

**Pages the audit listed as orphaned that should not get links:**
- `/collections/frontpage` (title "Home page"): hide it from search rather than link it. See 1.6.
- `/blogs/news`: empty. Remove it. See 1.6.
- `/collections/the-glass-skin-routine`: with one product, a collection page only duplicates the product page. See 1.6.
- `/pages/bottle-arrived` carries noindex. It looks like a post-purchase page, so leave it hidden unless the owner says it is meant to be found.

**Unpublished hub pages (start-here, ingredients, tutorials, all-guides, dry-skin, men):** leave all six unpublished during the two weeks. Each would add a thin page competing with the Journal index and the "7 reasons" pages. Revisit after there are 35 or more articles to sort.

### 1.4 The 404 redirect

- Create a URL redirect: **from** `/products/glassier-skin-salmon-dna-pdrn-serum` **to** `/products/glassier-skin-serum-korean-glass-skin-formula`.
- Then edit the pages that link to the dead address so they point straight at the live product URL: `/pages/about`, `/pages/real-results`, and the founder story article. The brief does not say which founder story; there are three (`why-we-built-glassier-skin`, `dave-nicole-glassier-skin-story`, `our-story`), so check all three. Two of them are redirected in 1.5, which removes their links anyway.

### 1.5 The seven June articles and the three drafts

**Round two:** the seven June articles are confirmed by publish date and match the round-one inference. The three drafts are confirmed as calmer rewrites of three of them, so the table now says which draft replaces which article. Two overlaps appeared in the confirmed URL list that round one could not see, and both are resolved here: a November PDRN explainer that covers the same search as the June one (row 1), and a third founder story, `why-we-built-glassier-skin` (rows 6 and 7).

**Condition on all three drafts (from the Reality Checker):** nobody on the team has read them. Each gets a claims read before it is pasted or published. A draft that fails is not used, and its June article is unpublished instead.

**How a draft "replaces" an article:** two ways, chosen per row. *Paste in place* means the draft's text goes into the existing June article (same URL, no redirect needed), and the unpublished draft is then deleted. *Publish and redirect* means the draft is published at its own URL, the June article is unpublished, and a redirect is added from the old URL to the new one. In Shopify a redirect only takes effect once the old URL stops loading, so unpublish first.

| # | URL | Decision | What to do |
|---|-----|----------|-----------|
| 1 | `/blogs/journal/what-is-salmon-dna-pdrn` | **Unpublish and redirect** to `/blogs/journal/salmon-dna-for-your-face-what-pdrn-really-does-and-what-it-cant` (changed from "rewrite" in round one) | No draft exists for this one, and the November article already answers the same search at greater length with Article, FAQPage and Person markup. Two pages for "what is salmon DNA PDRN" split what little authority the site has. Move any true, unique paragraph across first, then unpublish and redirect. Give the November article the search title (36): `What Is Salmon DNA PDRN in Skincare?` and make sure its first paragraph answers that question directly. It owns the definition; `/pages/pdrn-ingredient-report` owns "1% / 10,000 ppm". |
| 2 | `/blogs/journal/what-is-glass-skin-how-to-get-it` | **Replaced by draft `what-is-glass-skin-and-how-to-get-it`: paste in place, keep the June URL, delete the draft** | The two handles differ by one word, so publishing both, or redirecting one to the other, gains nothing. Paste the draft's text into the June article. Owns "what is glass skin". One H1; describe a look (dewy, even-looking, hydrated), never a guaranteed result. Title (36): `What Is Glass Skin and How to Get It` |
| 3 | `/blogs/journal/3-step-korean-skincare-routine` | **Replaced by draft `3-step-korean-skincare-routine-simple`: paste in place, keep the June URL, delete the draft** | The June handle is the cleaner match for the search, and other pages already link to it. Paste the draft's text in. Make it the main routine article that the other routine articles link up to. One H1, fix the description length. It owns "3 step Korean skincare routine" and "minimalist Korean skincare routine"; `/blogs/journal/do-you-need-10-step-korean-skincare-routine` keeps the "do I need 10 steps" question, and the Content Creator's article, published at its own new URL `/blogs/journal/korean-skincare-routine-after-40` with the title `Korean Skincare Routine After 40: 3 Steps` (41), keeps the age angle. That article is not this rewrite and does not replace the draft. Title (34): `The 3-Step Korean Skincare Routine` |
| 4 | `/blogs/journal/retinol-skin-barrier-damage-fix` | **Replaced by draft `retinol-red-dry-skin-what-to-change`: publish the draft, unpublish the June article, redirect old to new** | Here the old handle itself carries the claim ("barrier damage fix"), and the draft's handle is the calmer one, so the new URL is worth the redirect. Check the published draft says nothing about repairing or fixing skin: dryness and tightness some people notice with retinol, gentle routine habits, see a dermatologist if irritation persists. Link it to `/blogs/journal/niacinamide-and-retinol-together` and `/blogs/journal/retinol-for-beginners-how-to-start`, and make sure it does not repeat the beginners article's primary search. Title (39): `Retinol and Dry, Tight Skin: What Helps` |
| 5 | `/blogs/journal/best-serum-dry-irritated-skin-review` | **Unpublish and redirect** to `/blogs/journal/skincare-routine-for-dry-skin` (target changed from `/pages/sensitive-skin` now that this closer match is confirmed) | No draft replaces it. A brand reviewing its own product as "best", with "the only one that actually fixed it", is a claims and trust risk and a thin page. Nothing to carry over. |
| 6 | `/blogs/journal/our-story` | **Unpublish and redirect** to `/blogs/journal/why-we-built-glassier-skin` | No draft. With `/pages/about` there are four pages for one search (who is behind Glassier Skin). Copy any unique, true paragraph into the November story first. |
| 7 | `/blogs/journal/dave-nicole-glassier-skin-story` | **Unpublish and redirect** to `/blogs/journal/why-we-built-glassier-skin` (changed from "keep" in round one) | No draft. The November story is the newer one and, per the brief, the November set carries the structured data and the calmer wording, so it is the one to keep. Carry over only true first-person detail, and do not carry over "repaired her barrier". If the founders prefer the June telling, keep that text but put it at the November URL. Title for the kept story (40): `Our Story: Why We Sell One Serum, Not 14` |

**Summary of the three drafts:**

| Draft | Replaces | Method | URL that stays live |
|-------|----------|--------|---------------------|
| `what-is-glass-skin-and-how-to-get-it` | `what-is-glass-skin-how-to-get-it` | Paste in place, delete draft | `/blogs/journal/what-is-glass-skin-how-to-get-it` |
| `3-step-korean-skincare-routine-simple` | `3-step-korean-skincare-routine` | Paste in place, delete draft | `/blogs/journal/3-step-korean-skincare-routine` |
| `retinol-red-dry-skin-what-to-change` | `retinol-skin-barrier-damage-fix` | Publish draft, unpublish June article, redirect | `/blogs/journal/retinol-red-dry-skin-what-to-change` |

**Redirects to create from this section (five):** `what-is-salmon-dna-pdrn` to `salmon-dna-for-your-face-what-pdrn-really-does-and-what-it-cant`; `retinol-skin-barrier-damage-fix` to `retinol-red-dry-skin-what-to-change`; `best-serum-dry-irritated-skin-review` to `skincare-routine-for-dry-skin`; `our-story` to `why-we-built-glassier-skin`; `dave-nicole-glassier-skin-story` to `why-we-built-glassier-skin`. All under `/blogs/journal/`. After the merges, search every page for links to the five retired URLs and point them at the new ones. Net result: 27 published articles become 22, with no topic lost.

### 1.6 The three stray URLs

- `/blogs/news`: delete the empty blog, then add a redirect from `/blogs/news` to `/blogs/journal`.
- `/collections/frontpage`: first check whether a home page section uses this collection. If it does, keep it and hide it from search (set the collection's `seo.hidden` metafield to 1). If nothing uses it, delete it and redirect to `/`.
- `/collections/the-glass-skin-routine`: if it holds only the one serum or its bundles, hide it from search the same way, or delete it and redirect to the product page. Owner's call, since it may be used in ads.

### 1.7 One main heading per page

For the 12 pages with two H1s (about, real-results, the four "7 reasons" pages, and the June articles): keep the page or article title as the only H1 and change the second one, usually typed in the body editor as "Heading 1", to Heading 2. Suggested H1s for the pages: About: "About Glassier Skin"; Real results: "Customer Results"; the four landing pages: the same wording as their new titles.

### 1.8 Product page structured data (JSON-LD)

**Before pasting, check two things, or the page will carry two conflicting Product blocks:**
1. Judge.me can output its own rating markup (its "rich snippets" setting). Turn it off for now: rating markup stays off the site until the owner has documented how the reviews arrived. Whether that setting exists on the store's current Judge.me plan is something I could not confirm.
2. If the theme's product template has `{{ product | structured_data }}`, the audit would have found Product markup. It did not, so the product page is probably a custom or page-builder template. Paste the block below into a Custom Liquid block on the product template, or into the product section's code.

**Round three: the block below has no `aggregateRating`, no PDRN percentage and no FAQPage companion.** These were removed on the Reality Checker's fixes, and I agree with each.
- Rating: 621 reviews sit against 3 orders in 90 days. Until the owner documents in Judge.me how each review arrived, no rating is marked up. If they are documented as genuine reviews of this product collected on this site, add the object shown under "To add back later" below, with `ratingValue` and `reviewCount` matching the visible widget exactly. No individual `review` entries, because none may be invented.
- 1% PDRN: gate 1. The description and the `additionalProperty` entry come back only after the manufacturer's written answer.
- `brand` and `seller` carry `@id` values so they point at the same entity as the AI Citation Strategist's Organization and Brand markup. I could not open part 02 from this session, so the two `@id` values below are the usual pattern: replace them with the exact `@id` strings in part 02's block before pasting.

Placeholders in capitals inside double braces are facts only the owner has.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Product",
  "@id": "https://myglassierskin.com/products/glassier-skin-serum-korean-glass-skin-formula#product",
  "name": "Glassier Skin Salmon DNA PDRN Serum, 100 mL",
  "description": "Korean-made face serum with salmon DNA PDRN, niacinamide, sodium hyaluronate and 10 peptides including copper tripeptide-1. No added fragrance. 100 mL. Hydrates and improves the look of skin as the treat step of a 3-step routine.",
  "url": "https://myglassierskin.com/products/glassier-skin-serum-korean-glass-skin-formula",
  "image": [
    "{{OWNER: FULL URL OF MAIN PRODUCT IMAGE, SQUARE}}",
    "{{OWNER: FULL URL OF SECOND PRODUCT IMAGE}}"
  ],
  "brand": {
    "@type": "Brand",
    "@id": "https://myglassierskin.com/#brand",
    "name": "Glassier Skin"
  },
  "sku": "{{OWNER: SKU OF THE SINGLE-BOTTLE VARIANT}}",
  "gtin": "{{OWNER: BARCODE (UPC/EAN) IF THE BOTTLE HAS ONE, OTHERWISE DELETE THIS LINE}}",
  "category": "Health & Beauty > Personal Care > Cosmetics > Skin Care > Facial Serums",
  "countryOfOrigin": {
    "@type": "Country",
    "name": "KR"
  },
  "size": "100 mL",
  "additionalProperty": [
    {
      "@type": "PropertyValue",
      "name": "Added fragrance",
      "value": "None"
    }
  ],
  "offers": {
    "@type": "Offer",
    "url": "https://myglassierskin.com/products/glassier-skin-serum-korean-glass-skin-formula",
    "price": "79.99",
    "priceCurrency": "USD",
    "availability": "https://schema.org/InStock",
    "itemCondition": "https://schema.org/NewCondition",
    "seller": {
      "@type": "Organization",
      "@id": "https://myglassierskin.com/#organization",
      "name": "Glassier Skin",
      "url": "https://myglassierskin.com"
    },
    "shippingDetails": {
      "@type": "OfferShippingDetails",
      "shippingRate": {
        "@type": "MonetaryAmount",
        "value": "0",
        "currency": "USD"
      },
      "shippingDestination": [
        { "@type": "DefinedRegion", "addressCountry": "US" },
        { "@type": "DefinedRegion", "addressCountry": "CA" }
      ],
      "deliveryTime": {
        "@type": "ShippingDeliveryTime",
        "handlingTime": {
          "@type": "QuantitativeValue",
          "minValue": "{{OWNER: MIN DAYS TO DISPATCH}}",
          "maxValue": "{{OWNER: MAX DAYS TO DISPATCH}}",
          "unitCode": "DAY"
        },
        "transitTime": {
          "@type": "QuantitativeValue",
          "minValue": "{{OWNER: MIN DAYS IN TRANSIT}}",
          "maxValue": "{{OWNER: MAX DAYS IN TRANSIT}}",
          "unitCode": "DAY"
        }
      }
    },
    "hasMerchantReturnPolicy": {
      "@type": "MerchantReturnPolicy",
      "applicableCountry": ["US", "CA"],
      "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
      "merchantReturnDays": 90,
      "returnMethod": "https://schema.org/ReturnByMail",
      "returnFees": "{{OWNER: https://schema.org/FreeReturn IF YOU PAY RETURN POSTAGE, OTHERWISE https://schema.org/ReturnFeesCustomerResponsibility}}"
    }
  }
}
</script>
```

Notes on the block:
- **Prices (confirmed by the coordinator from Shopify, 2026-12-13):** 1 bottle $79.99, 2 bottles $120.00, 3 bottles $149.99, 4 bottles $189.99. The block marks up the single bottle at `"price": "79.99"`, which is the price a visitor sees first on this URL.
- **No compare-at price, on purpose.** The store's compare-at prices ($149.99, $299.98, $449.97, $599.96) are unconfirmed as prices the serum ever sold at, so the block has no `priceSpecification`, no strikethrough or list price, and no `priceValidUntil` implying a sale. Do not add them. If an app or the theme outputs its own Product markup with a "was" price, switch that off, or the two blocks will disagree. The same goes for visible "was" prices and percent-off badges: the owner decides on Dec 14 whether they are proven or removed (owner item 22, no longer optional), and Google Merchant Center is not connected before that, because the feed may send the compare-at price to Google as the regular price.
- **"10 peptides"** in the description, per the owner's decision. The label lists eleven peptide names because Tripeptide-1 appears plain and as Copper Tripeptide-1, counted once; the visible page should say so in one line, or a careful reader will count eleven.
- **To add back later, each only when its gate clears.** After the reviews are documented, add between `additionalProperty` and `offers`: `"aggregateRating": {"@type": "AggregateRating", "ratingValue": "{{OWNER: AVERAGE SHOWN IN THE WIDGET}}", "bestRating": "5", "worstRating": "1", "reviewCount": "{{OWNER: COUNT SHOWN IN THE WIDGET}}"},`. After gate 1, add to `additionalProperty`: `{"@type": "PropertyValue", "name": "PDRN concentration stated on packaging", "value": "{{OWNER: THE MANUFACTURER'S EXACT WORDING}}"}`, and add the figure to the description in the same words.
- **No FAQPage block on this page.** Visible questions are fine. The block is valid, and complete, without rating or FAQ markup.
- Google's product listing guidance expects a single `Offer` with one price, so the bundles are left out rather than expressed as a price range. If the bundles are variants of this product, the cleaner long-term version fills `price`, `availability` and `sku` from Liquid (`product.selected_or_first_available_variant`) so the markup never drifts from the live price.
- If free shipping or the 90-day guarantee has conditions (a minimum order, opened bottles excluded, Canada handled differently), the block must say what the policy pages say. Owner to confirm.
- Change `availability` if the product goes out of stock.
- After pasting, test the product URL in Google's Rich Results Test and fix anything it reports. Markup makes the page eligible for price display; Google decides whether to show it. There will be no stars, because there is no rating markup.
- The description deliberately leaves out "8 forms of hyaluronic acid" (the brief says the printed list shows sodium hyaluronate only).
- Also add alt text to the 12 product images the audit flagged. Pattern: "Glassier Skin Salmon DNA PDRN Serum 100 mL bottle, front label", "ingredient list on the back label", "serum texture on the back of a hand". Any image showing the micro-stamp gets no descriptive alt text for now (leave it empty) until the owner says what the stamp is, in line with owner item 18.

---

## 2. Keyword map

All difficulty ratings are my estimates from reading who ranks (large publishers, retailers and brands for head terms; thin or no dedicated pages for the long-tail), on a scale of Low / Low-Medium / Medium / High for a site with near-zero authority. No search volumes are given because there is no Search Console or keyword tool data; as an estimate, every row here is a low-volume search (tens to low hundreds a month), which is the point: low volume, high intent, weak competition. No row is a promise of a ranking.

Each search has one owner page. No two pages share a primary search.

| # | Search (and close variants) | Intent | Owner page | Est. difficulty |
|---|-----------------------------|--------|-----------|-----------------|
| 1 | glassier skin; glassier skin serum; myglassierskin | Navigational (brand) | `/` (home) | Low. Realistic first win once the title and description exist and other sites mention the brand |
| 2 | glassier skin reviews; is glassier skin legit | Commercial check | **No owner page for now.** `/pages/real-results` only after the owner documents how the 621 reviews arrived; until then nothing is optimised for this search and no link points there | Low, but gated on the reviews answer |
| 3 | salmon DNA PDRN serum 100 mL; large PDRN serum | Transactional | Product page | Medium. Retailers and big brands hold the head term; the size modifier is the opening |
| 4 | 1% PDRN serum; PDRN serum with stated concentration | Informational, close to purchase | `/pages/pdrn-ingredient-report`, **after gate 1**. Until then the page owns "what is in this serum" and does not state the figure in its title or description | Low-Medium |
| 4b | 10,000 ppm PDRN meaning; PDRN ppm to percent; how to read a PDRN serum label | Informational | **The Content Creator's label guide**, `/blogs/journal/how-to-read-a-pdrn-serum-label`, title and H1 "How to Read a PDRN Serum Label: ppm vs %" (Dec 22, gate 1) | Low-Medium |
| 5 | what is salmon DNA PDRN; salmon sperm serum what is it | Informational | `/blogs/journal/salmon-dna-for-your-face-what-pdrn-really-does-and-what-it-cant` (November article; the June `what-is-salmon-dna-pdrn` redirects into it) | High for the head phrase (magazines rank). Kept for topic coverage and AI answers, not a two-week win |
| 6 | how to use PDRN serum; can you use PDRN with retinol; PDRN with vitamin C | Informational, how-to | `/blogs/journal/how-to-use-pdrn-serum-and-what-to-pair-it-with` (existing; add retinol and vitamin C questions to its FAQ) | Medium |
| 7 | PDRN vs niacinamide | Comparison (ingredient) | `/blogs/journal/pdrn-vs-niacinamide-use-together` (existing) | Low-Medium |
| 8 | which PDRN serums state their concentration; PDRN serum percentage; how much PDRN is in a serum | Comparison, research | **New article A** | Low. Few pages answer it directly |
| 9 | medicube pdrn serum vs anua pdrn serum; medicube vs anua pdrn | Comparison (brands) | **New article B** | Medium. Other blogs target it, but searchers are already buying PDRN |
| 10 | 100 ml serum worth it; serum cost per ml; how long does 100 ml of serum last | Commercial research | **New article C** | Low |
| 11 | PDRN serum after 40; PDRN for mature skin; Korean skincare routine after 40 | Informational, close to purchase | **The Content Creator's article at `/blogs/journal/korean-skincare-routine-after-40`**, "Korean Skincare Routine After 40: 3 Steps" (Dec 17; replaces my article D) | Low-Medium |
| 12 | salmon PDRN vs plant PDRN; vegan PDRN vs salmon PDRN | Comparison (ingredient source) | **New article E** | Low-Medium |
| 13 | does PDRN serum smell like fish; PDRN serum fish allergy; PDRN serum shelf life | Question | **New article F** | Low |
| 14 | minimalist Korean skincare routine; 3 step Korean skincare routine | Informational | `/blogs/journal/3-step-korean-skincare-routine` (rewrite) | Medium |
| 15 | PDRN serum no fragrance; simple serum for sensitive skin | Commercial | `/pages/sensitive-skin` | Low-Medium. "Sensitive skin serum" alone is High; the PDRN and fragrance modifiers are the opening |
| 16 | salmon DNA facial San Francisco; PDRN facial Bay Area; Rejuran San Francisco cost | Local research before booking a clinic | **Bay Area metro page** (section 4.2) | Medium. Clinics and booking sites hold the top, and the map results are closed to an online-only store. The opening is the cost-guide results below them |
| 17 | PDRN serum vs Rejuran; salmon DNA facial vs serum; topical PDRN vs injections | Comparison (product vs treatment) | **New article M** (section 4.3) | Low-Medium |
| 18 | how much does a salmon DNA facial cost; Rejuran cost US; PDRN microneedling cost | Informational, price research | **Article M** for national ranges. A metro page owns the search only when the city is in it | Medium. Clinics and at least one device seller already publish cost guides |
| 19 | what serum to use after microneedling; PDRN serum after professional microneedling | Question | **Article M**, one section. The answer is "follow your provider's aftercare instructions", with no product recommendation for freshly treated skin | Medium. Caution outranks traffic here |
| 20 | is at-home microneedling safe; derma stamp with serum at home | Question, safety | **Not given its own page for now.** One cautious section in article M. Gated on what the micro-stamp is | Medium |
| 21 | PDRN search interest by city; which US cities search microneedling most | Data story, mostly for journalists and AI answers | **`/pages/pdrn-index`** (section 4.4) | Low. Its job is earning links and mentions, not traffic of its own |

Rows 16 to 21 were added in round two for the owner's city and microneedling direction. The same warning applies: these are estimates, and none is a promise of a ranking. Local searchers on rows 16 and 18 are looking for a clinic, not a serum, so expect few sales per visit; the value is being a useful, quotable source in those cities.

Deliberately left out: "best PDRN serum" (publishers and affiliate roundups hold it; the PR part should get the product into those roundups instead), and "PDRN serum dupe" and "cheap PDRN serum" (price-sensitive, wrong buyer for a $79.99 bottle). Round one also left out clinic treatments; rows 16 to 20 now cover them at the owner's direction, on two January pages only and with no treatment claim for the serum.

**Boundaries to hold (the one-owner check):**
- Home owns the brand name. The product page owns "salmon DNA PDRN serum" plus size. The home title must not repeat "salmon DNA".
- Four pages sit near the number, so each gets one job. `/pages/pdrn-ingredient-report` owns this bottle's ingredient facts ("1% PDRN serum"). The Content Creator's article owns the general explanation (what ppm and percent mean, how to read any label). My article A owns the cross-brand table (which brands state an amount), and is the same page as the PR Manager's proposed dated "PDRN label check": one URL, not two. `/blogs/journal/salmon-dna-for-your-face-what-pdrn-really-does-and-what-it-cant` owns the definition of PDRN. Each links to the other three and does not re-explain their part.
- `/pages/routine-guide` owns "how to use this serum". `/blogs/journal/3-step-korean-skincare-routine` owns the general routine.
- `/pages/women-in-their-40s` is the sales page. The Content Creator's "three-step Korean routine after 40" article is the informational owner of "PDRN after 40" and "routine after 40" and links to the sales page; the sales page title does not use either phrase. That article must not take "3 step Korean skincare routine" without the age: that stays with `/blogs/journal/3-step-korean-skincare-routine`, so its title and H1 need "after 40" in them.
- Clinic treatments and microneedling (rows 16 to 20) belong to article M and the metro pages only. No other page, and no product or landing page, should pick up "microneedling" in a title or heading.
- The existing how-to article owns pairing questions (retinol, vitamin C). New article F must not answer them; it links to the how-to.

---

## 3. Schedule, and the articles (two in the window, the rest in January)

### The reconciled schedule (round three): part 07 section 2 replaces my earlier dates

My round-two schedule (six pieces between Dec 15 and Dec 26) is withdrawn. The Reality Checker's sum of the team's own estimates is about 95 to 120 founder hours against a realistic 25 to 30, and I accept the cut. The table below is the part of the reconciled schedule that concerns this file. For anything not listed here, and for any difference in dates, part 07 section 2 is the schedule. "Gate 1" is the manufacturer's written answer on what the 1% refers to and the printed ingredient name.

| Day | From this part | Gated on |
|-----|----------------|----------|
| Mon Dec 14 | Connect Search Console and Bing, submit the sitemap, and check whether the site is indexed at all (if the home page is not in Google's index, that is the first finding and changes the order of everything else). 404 redirect and the dead links (1.4). The owner emails the manufacturer, checks how the reviews arrived, and decides the compare-at prices | Nothing. This day unblocks the rest |
| Tue Dec 15 | The ten titles and descriptions in 1.2 (no "1%", "10 peptides"). New menu and footer without "Results" (1.3). Product JSON-LD without rating and without the 1% (1.8). Unpublish and redirect four June articles: `what-is-salmon-dna-pdrn`, `best-serum-dry-irritated-skin-review`, `our-story`, `dave-nicole-glassier-skin-story` (1.5) | Owner's yes |
| Wed Dec 16 | Claims read and one-heading fix on the nine unread live pages (1.7). Claims read of the three drafts, then paste two into their June URLs and publish the retinol draft with its redirect (1.5) | Each draft passes its claims read. One that fails is not used; the June article is unpublished instead |
| Thu Dec 17 | **Content Creator's article "Korean Skincare Routine After 40: 3 Steps"** goes live at `/blogs/journal/korean-skincare-routine-after-40`. Request indexing | Its outbound links opened and confirmed; "10 peptides"; no micro-stamp paragraph; no link to the label guide until that is live |
| Fri Dec 18 | Add the AI Citation Strategist's fact sheet to the footer "Guides" column, if it goes live | Gate 1, on their side |
| Mon Dec 21 | First look at Search Console: pages indexed, impressions for the brand name | None |
| Tue Dec 22 | **Content Creator's article "How to Read a PDRN Serum Label: ppm vs %"** goes live at `/blogs/journal/how-to-read-a-pdrn-serum-label`. Request indexing. Add its link from `/pages/pdrn-ingredient-report` and from the routine-after-40 article | **Gate 1.** If it is open, nothing publishes this day |
| Sun Dec 27 | Fortnight review: sessions by source, pages indexed, brand-name impressions, which gates are still open | None |

Nothing is published on Dec 19, 20, or Dec 24 to 26.

**January, in order (all of my own articles and the city work):**
- Mon Jan 4: article A, the dated "PDRN label check" page, at `/blogs/journal/pdrn-serum-concentration-which-brands-disclose`. One page, not two. Nobody has claimed the writing; the owner assigns it. It needs gate 1 and every brand's own listing opened and dated.
- Jan 5 to 7: the PR Manager's one press wave, which this page supports.
- After that: my articles C, E, F and B (B depends on A's table; F's micro-stamp question stays out until the stamp answer).
- The Bay Area page, when its research is complete (section 4.2). Article M only after the micro-stamp question is closed (section 4.3). The PDRN Index page when two clean Trends pulls exist (section 4.4).
- Shortening the remaining article titles (fix 10 in section 1).

**Not created:** my article D. The Content Creator's routine-after-40 article covers that reader.

Request indexing in Search Console the day each piece goes live. Each article gets Article + FAQPage + Person markup in the same pattern as the November articles (articles only; never the product page), one H1, a named author, the date, and a short "how we checked" line. Each new article should exist because it carries an owner fact or a table nobody else has; there is no standing commitment to a number of articles a week.

I have not read the Content Creator's two articles. Their internal journal links should use the confirmed handles in `round2.md` and the redirect targets in 1.5.

Rules for all of the articles below (January): cosmetic language only (hydrates, looks, feels); no invented study, quote, review or award; competitor prices and label statements re-read on the brand's own page on publishing day, dated, and linked; where Glassier is not the better choice, say so. Typed title lengths are 43 characters or fewer.

### Article A: which PDRN serums say how much PDRN they contain

- URL: `/blogs/journal/pdrn-serum-concentration-which-brands-disclose`
- Title (43): `Which PDRN Serums State Their PDRN Percent?`
- H1: Which PDRN Serums Tell You How Much PDRN Is Inside?
- Description: `We read the labels and US listings of popular PDRN serums to see which state a PDRN amount in percent or ppm, which do not, and what the number means.`
- Outline:
  1. Short answer in the first 60 words: some brands state an amount, many do not, and a stated number is not the same as a better product.
  2. Percent and ppm in one paragraph (10,000 ppm equals 1%), linking to the ingredient report for the full explanation.
  3. Table: brand, product, size, price on the date checked, PDRN amount as stated by the brand, source link, date checked. Rows: Medicube, Anua, The INKEY List, Rejuran, Medik8, Glassier Skin. Write "not stated on the US listing as of [date]" where that is the case; never guess a figure.
  4. Why a number can mislead: some ppm figures describe a supplier's ingredient solution, not pure PDRN, and source and purity differ. Say plainly what Glassier's own 1% refers to, which the owner must confirm with the manufacturer (see the owner table).
  5. What a third-party roundup found: the brief notes one roundup reporting 7 of 16 popular PDRN serums state no amount on their US listing. Attribute it by name and link it; do not present it as our finding.
  6. How to read a PDRN label in the shop: the INCI name (sodium DNA), its position in the list, a stated amount, bottle size.
  7. FAQ: Is a higher percentage better? Is 1% PDRN a lot? Why don't brands say? What does ppm mean?
- Internal links: `/pages/pdrn-ingredient-report` ("PDRN ingredient report"), product page ("Glassier Skin Salmon DNA PDRN Serum"), article B ("Medicube vs Anua vs Glassier") once it exists, the Content Creator's label guide at `/blogs/journal/how-to-read-a-pdrn-serum-label` ("how to read a PDRN serum label"), `/blogs/journal/salmon-dna-for-your-face-what-pdrn-really-does-and-what-it-cant`.

### Article B: Medicube vs Anua vs Glassier

- URL: `/blogs/journal/medicube-vs-anua-vs-glassier-pdrn-serum`
- Title (40): `Medicube vs Anua vs Glassier PDRN Serums`
- H1: Medicube vs Anua vs Glassier Skin: Three PDRN Serums Side by Side
- Description: `Medicube, Anua and Glassier Skin PDRN serums compared on bottle size, price per mL, stated PDRN amount, fragrance and who each one suits. We sell one of them.`
- Outline:
  1. Disclosure in the first lines: this is written by Glassier Skin, which makes one of the three.
  2. Side-by-side table: size, price, price per mL, PDRN amount as stated by the brand, other headline ingredients as listed, fragrance statement, where to buy. From the brief (third-party listed prices, estimates): Medicube about $24 for 30 mL, about $0.80 per mL; Anua about $28 for 30 mL, about $0.93 per mL (my arithmetic); Glassier $79.99 for 100 mL, about $0.80 per mL. Re-check all on publishing day.
  3. The honest reading: per mL, Glassier and Medicube cost about the same. The differences are bottle size, upfront cost, and what each label states.
  4. Who should choose Medicube (wants to try PDRN for about $24, likes the brand's wider range).
  5. Who should choose Anua (already uses Anua, wants a capsule-style hydrating serum).
  6. Who should choose Glassier (wants one large bottle, no added fragrance, a 90-day guarantee; and a stated amount on the label only if gate 1 has been cleared and in the manufacturer's wording).
  7. What none of the three can promise: these are cosmetics, results vary, patch test.
  8. FAQ: Is Medicube or Anua better for dry skin? Which is the better value? Can I use two PDRN serums together?
- Internal links: article A ("which PDRN serums state their percent"), article C ("is a 100 mL serum worth it"), product page, `/pages/pdrn-ingredient-report`.
- Outbound links: each brand's own product page.

### Article C: is a 100 mL serum worth it

- URL: `/blogs/journal/100-ml-serum-cost-per-ml`
- Title (39): `Is a 100 mL Serum Worth It? Cost Per mL`
- H1: Is a 100 mL Serum Worth It? How to Work Out Cost Per mL and Per Day
- Description: `Most serums come in 30 mL. Here is how to compare a 100 mL bottle by cost per mL, how long it lasts at normal use, and when a small bottle is the smarter buy.`
- Outline:
  1. Short answer: a big bottle is worth it only if you will finish it before it expires and you already know the product suits you.
  2. The sum: price divided by mL. Glassier's own figures are confirmed (coordinator, 2026-12-13): one bottle $79.99, $0.80 per mL; two bottles $120.00, $0.60; three $149.99, $0.50; four $189.99, $0.475. Competitor examples from the brief are third-party listed prices (estimates, to re-check): about $24 for 30 mL is about $0.80; about $18 for 30 mL is about $0.60; about $96 for 30 mL is about $3.20. State plainly that a single Glassier bottle is level with Medicube per mL and dearer than The INKEY List, and that the per-mL saving only appears with the bundles, which also means buying 200 mL or more up front. No "was" price and no percent-off anywhere in the article.
  3. How long 100 mL lasts: show the arithmetic with the amount per use left as a variable the owner fills in from the label directions, then days at once and twice daily. Do not print a number of months until the owner supplies the amount per use.
  4. When a 30 mL bottle is the better buy: trying an ingredient for the first time, travel, a short period-after-opening.
  5. Period after opening: `{{OWNER: THE PAO SYMBOL ON THE BOTTLE, FOR EXAMPLE 12M}}` and how to store an open bottle.
  6. Fewer bottles, less packaging and one reorder: the "one bottle instead of fourteen" idea, stated as convenience and not as an environmental claim.
  7. FAQ: How many mL of serum per use? Does serum go off? Is a bigger bottle less hygienic?
- Internal links: `/blogs/journal/how-much-serum-should-you-use` ("how much serum to use"), product page, article B, `/pages/routine-guide`.

### Article D: PDRN serum after 40 (round two: not published separately)

The Content Creator's article at `/blogs/journal/korean-skincare-routine-after-40` ("Korean Skincare Routine After 40: 3 Steps", Dec 17) covers this reader, and two articles for her would compete with each other. The outline below is kept only as a checklist: points 1, 5 and 6 and the FAQ questions should appear in the Content Creator's article, and the URL below is not created.

- URL (not created): `/blogs/journal/pdrn-serum-after-40`
- Title (35): `PDRN Serum After 40: What to Expect`
- H1: PDRN Serum After 40: What It Can and Cannot Do for How Your Skin Looks
- Description: `A plain guide to using a PDRN serum in your 40s and 50s: what a cosmetic serum can do for hydration and the look of skin, how to use it, and what to skip.`
- Outline:
  1. Short answer: a PDRN serum is a hydrating cosmetic step; it can help skin look and feel more hydrated and smoother, and it does not change skin structure or replace sunscreen or a dermatologist.
  2. What tends to change in how skin looks and feels after 40 (drier, less bounce in appearance), in general terms with no medical claims.
  3. What is in a typical PDRN serum and what each ingredient is used for in cosmetics: PDRN, niacinamide, sodium hyaluronate, peptides.
  4. A short routine for this age group: cleanse, treat, seal, sunscreen in the morning. Where retinol fits if you already use it, linking to the pairing article instead of re-answering it.
  5. Realistic expectations: what to look for over the first weeks of consistent use (how skin feels after application, how makeup sits), stated as things to observe, with no numbers or timelines promised.
  6. When to see a professional instead of buying a serum.
  7. FAQ: Is 45 too late to start? Can I use it around the eyes (per label directions)? PDRN or retinol after 40? Morning or night?
- Internal links: `/pages/women-in-their-40s` ("7 reasons women in their 40s use one serum"), `/blogs/journal/how-to-use-pdrn-serum-and-what-to-pair-it-with`, `/blogs/journal/niacinamide-and-retinol-together`, `/blogs/journal/morning-vs-night-skincare-routine`, product page.

### Article E: salmon PDRN vs plant PDRN

- URL: `/blogs/journal/salmon-pdrn-vs-plant-pdrn`
- Title (41): `Salmon PDRN vs Plant PDRN: The Difference`
- H1: Salmon PDRN vs Plant-Based PDRN: What Is the Difference?
- Description: `Salmon DNA PDRN and plant-based or "vegan" PDRN compared: where each comes from, how brands label them, and how to choose if you avoid animal ingredients.`
- Outline:
  1. Short answer: both are DNA fragments used as cosmetic skin-conditioning ingredients; they differ in source, labelling and how long each has been used in Korean skincare.
  2. Where salmon PDRN comes from and how it appears on a label.
  3. What plant-based PDRN is, with named examples from the brands' own pages (The INKEY List describes its PDRN as plant-derived, per the brief; confirm on its page).
  4. Table: source, typical label name, vegan or not, examples, price range (estimates, dated).
  5. Which to choose: vegans, vegetarians and anyone avoiding fish-derived ingredients should choose plant-based, and Glassier is not for them. People who want the salmon-derived ingredient that Korean skincare is known for can choose salmon.
  6. What cannot be said: no cosmetic brand, including this one, should claim one source "works better" without evidence. Do not cite or summarise studies unless the Reality Checker verifies the source.
  7. FAQ: Is salmon PDRN cruelty-free? (Answer only with what the manufacturer documents: `{{OWNER}}`.) Is plant PDRN the same molecule? Does salmon PDRN contain fish protein? (Refer to the manufacturer; see article F.)
- Internal links: `/blogs/journal/salmon-dna-for-your-face-what-pdrn-really-does-and-what-it-cant`, `/pages/pdrn-ingredient-report`, article A and article F once they are live in January, product page.

### Article F: PDRN serum questions

- URL: `/blogs/journal/pdrn-serum-faq`
- Title (42): `PDRN Serum FAQ: Smell, Allergy, Shelf Life`
- H1: PDRN Serum Questions: Smell, Fish Allergy, Shelf Life and More
- Description: `Short, plain answers to the questions people ask before buying a salmon PDRN serum: does it smell, is it OK with a fish allergy, how long it keeps, and more.`
- Outline (each as a question heading with a 40 to 60 word answer first, then detail; this format suits both featured answers and the AI Citation Strategist's work):
  1. Does salmon PDRN serum smell like fish? (`{{OWNER: DESCRIBE THE ACTUAL SCENT; THE FORMULA HAS NO ADDED FRAGRANCE}}`)
  2. Can I use it if I have a fish allergy? (Do not reassure. Answer: it is salmon-derived; speak to your doctor or allergist before use and patch test; add whatever allergen statement the manufacturer provides: `{{OWNER}}`.)
  3. Can I use it while pregnant or breastfeeding? (Answer: ask your doctor; we do not give medical advice.)
  4. How long does an open bottle keep? (`{{OWNER: PAO FROM THE BOTTLE}}`)
  5. How should I store it?
  6. Is it sticky? What is the texture like? (`{{OWNER}}`)
  7. Where is it made? (Korea, per the brief.)
  8. What is in it? (Full ingredient list exactly as printed on the pack. Sodium hyaluronate, not "8 forms of hyaluronic acid".)
  9. Gated, and left out until the owner says what the micro-stamp is: "What is the micro-stamp set and do I have to use it?" If it is ever answered: what is in the box, that it is optional, and no "absorbs deeper" claim.
  10. What if it does not suit me? (90-day money-back guarantee, with the real conditions: `{{OWNER}}`.)
- Internal links: `/blogs/journal/how-to-use-pdrn-serum-and-what-to-pair-it-with` (for "can I use it with retinol or vitamin C", which this article does not answer), `/pages/sensitive-skin`, `/pages/routine-guide`, article E, refund policy, product page.

**Links back into the new articles:** in the window, link `/pages/women-in-their-40s` to `/blogs/journal/korean-skincare-routine-after-40`, and `/pages/pdrn-ingredient-report` to `/blogs/journal/how-to-read-a-pdrn-serum-label` once each is live. In January, as each goes live: article A from `/pages/pdrn-ingredient-report`, article F from the product page ("common questions"), and articles B and C from article A, so none is orphaned. Never link to a URL that is not live yet. The Journal index lists them automatically.

---

## 4. Cities and microneedling (round two, the owner's new direction)

### 4.1 What this can and cannot do

- An online-only store cannot appear in Google's local map results for San Francisco or any other city: those need a real, verified location there. The coordinator has already told the owner this, and nothing here tries to get around it (no virtual office, no fake address, no Business Profile for a place the business is not).
- Pages that swap a city name into the same text ("PDRN serum in San Francisco", "PDRN serum in Los Angeles") are doorway pages under Google's spam policies. None is planned.
- What is left, and is legitimate: a small number of pages that are each a real local reference for people researching clinic treatments in that metro, and that say honestly where a cosmetic serum does and does not fit. The searcher is looking for a clinic. Most will not buy a serum. The return is being a useful source that local press, clinics' clients and AI answer engines can quote, plus a share of readers who decide a clinic is not for them yet.
- Product claims on these pages stay cosmetic: the serum hydrates and improves the look and feel of skin. It is not a treatment, not an alternative to one, and not an aftercare product. No "absorbs deeper", no "clinic results at home".

### 4.2 The one metro page: San Francisco Bay Area (January)

Round three: this page is January work, published only when the research below is complete (plan about 6 hours). It is the only metro page proposed. See "Metros two to five" below for why no others are approved in advance.

- URL: `/pages/pdrn-treatments-san-francisco-bay-area`
- Title (40, total 56): `PDRN Facials in the Bay Area: Cost Guide`
- H1: Salmon DNA (PDRN) Facials and Microneedling in the San Francisco Bay Area: What They Are and What They Cost
- Description (about 155): `What salmon DNA (PDRN) facials, Rejuran and microneedling cost at Bay Area clinics, from published prices, who may perform them, and where a serum fits.`
- Markup: Article (or WebPage) + FAQPage + BreadcrumbList, with a visible "prices checked on [date]" line. No LocalBusiness markup: the business is not located there.
- Outline:
  1. Short answer in the first 60 words: what these treatments are, the price range found at Bay Area clinics on the date checked, and that this page is written by a company that sells a serum, not a clinic.
  2. The treatments, in plain words: a "salmon DNA" or PDRN facial, Rejuran, microneedling with a PDRN product applied, and how clinics describe each. Describe, do not endorse, and make no claim about results.
  3. The regulatory position in the US, stated only from the FDA's own pages opened on publishing day: whether any PDRN product is approved for injection in the US, and what that means for how US clinics offer it. This is the fact most city searchers do not know, and it must be sourced or left out.
  4. Price table from published clinic prices: clinic name, city or neighbourhood, treatment name as the clinic words it, price, what it includes (per session, package, product included), source link, date checked. Minimum eight clinics across San Francisco, the Peninsula, the South Bay and the East Bay. Then the range and the median, calculated from the table and nothing else.
  5. Who may perform microneedling in California: what the state boards say about estheticians, nurses and physician supervision, quoted and linked. What to ask a clinic before booking (who performs it, their licence, what product is used, what aftercare is given).
  6. What a topical serum can and cannot do in comparison: it is a cosmetic that hydrates and improves the look of skin with daily use; it is not a procedure, and it is not comparable in what it does. Cost per day as arithmetic from the confirmed prices, with no "instead of a clinic" framing.
  7. If you are having a treatment: follow your provider's aftercare instructions, and ask them before putting any product, including ours, on treated skin.
  8. Bay Area notes that are true and sourced, or omitted: local climate and humidity figures from a named weather source, and delivery time to Bay Area addresses from the owner's real shipping data.
  9. FAQ: How much is a salmon DNA facial in San Francisco? Is Rejuran available in California? Who can legally do microneedling in California? Is at-home microneedling the same thing? (No, with the caution from 4.3.) Can a serum replace a clinic treatment? (No.)
- Internal links out: article M ("serum vs clinic treatments"), `/pages/pdrn-ingredient-report`, the PDRN Index once live, product page (one link, low on the page).
- Internal links in: footer "Guides" column, article M, the PDRN Index.

**Local facts that must be researched, opened and dated before this page is written** (I could not open clinic or regulator pages from this session, so none of this is done):

| Fact | Where to get it | Note |
|------|-----------------|------|
| Published prices from at least eight Bay Area clinics offering PDRN, Rejuran or microneedling | Each clinic's own treatment or pricing page | Leads only, from unopened search-result summaries, to verify or discard: one San Francisco listing for RF microneedling with a PDRN product "from $450", and a third-party estimate of about $350 for plain microneedling in the city. Neither may be published until the page itself is opened |
| Whether any PDRN product is FDA-approved for injection, and its status as a topical | FDA's own website | Do not rely on a clinic's or a blog's wording |
| Who may perform microneedling in California | California Board of Barbering and Cosmetology, Medical Board of California, Board of Registered Nursing | Quote the board's own statement and link it |
| Bay Area search interest in PDRN, Rejuran and microneedling against the US | The owner's Google Trends export (4.4) | Relative index, not a count of searches |
| Climate facts, if used | NOAA or the National Weather Service | Only if relevant to how skin feels; no claim that the serum counters climate |
| Delivery time and cost to Bay Area ZIP codes | The owner's Shopify shipping settings and past orders | Owner fact |
| Clinics willing to be quoted, if any | Email, via the PR Manager | Optional. A real quote with permission, or no quote |

**The test every metro page must pass (this is what keeps it from being a doorway):**
1. At least eight local clinic prices, each from an opened, linked, dated source. No table, no page.
2. The state or provincial rules on who may perform the procedure, from that jurisdiction's own regulator. These genuinely differ: California, New York, Washington and Hawaii each have their own boards, and a Canadian metro falls under Health Canada and provincial colleges.
3. Local search-interest figures from the Trends export for that metro.
4. As an estimate of the bar: at least 60 percent of the words on the page should be specific to that metro. The explanation of what the treatments are is not repeated in full; each metro page gives two sentences and links to article M.
5. A reader in that city who never buys anything should still be glad they read it.

If a metro cannot pass all five, it does not get a page.

**Metros two to five: not proposed, and no go-ahead is asked for.** The Reality Checker's point is that a pre-approved set on one URL pattern is the shape of a doorway set for a store with no presence in any of those cities, whatever safeguards are written around it. I accept that and withdraw the round-two request. One page is published. After about eight weeks of Search Console data the owner decides, from that data and the Trends export, whether a second page is justified at all; if one is, it must pass the five-point test above on its own and gets its own approval. No candidate list and no shared URL pattern are set now.

### 4.3 Article M: PDRN serum vs clinic treatments

This is the one national article that holds the explanation, so the Bay Area page does not repeat it. Round three: January, and only after the micro-stamp question is closed, because an article telling readers to see a professional before any needling cannot sit beside an unexplained stamp in every box.

- URL: `/blogs/journal/pdrn-serum-vs-salmon-dna-facial-vs-rejuran`
- Title (42, total 58): `PDRN Serum vs Salmon DNA Facial vs Rejuran`
- H1: PDRN Serum, Salmon DNA Facial or Rejuran: What Is the Difference?
- Description (about 150): `A PDRN serum, a salmon DNA facial and Rejuran are three different things. What each is, who performs it, typical US costs, and what a serum cannot do.`
- Outline:
  1. Short answer: a serum is a cosmetic you apply at home; a salmon DNA facial and Rejuran are clinic procedures performed by licensed providers. They share an ingredient name, not an effect, and a serum is not a substitute.
  2. Table: what it is, who does it, where, how often (as clinics describe it), typical US cost with sources, regulatory status with source.
  3. US cost ranges, from clinics' published prices in several states, each linked and dated. Until those are opened, no figure is printed. Link to the Bay Area page for local prices.
  4. What a cosmetic serum can do, and its limits: hydrates, improves the look and feel of skin; does not treat, repair or change skin structure.
  5. Microneedling, briefly and cautiously: what professional microneedling is and why it is done by trained, licensed people. At-home needling carries risk (irritation, infection, marks, especially with poor hygiene or on active skin conditions); talk to a dermatologist or licensed provider first. We do not give instructions for it.
  6. After a professional treatment: use what your provider tells you to use. Ask them before applying any other product, including this serum.
  7. The micro-stamp that ships with the serum: one factual sentence, written only after the owner states what it is and whether it pierces skin. Until then the stamp is not mentioned in this article at all, in line with the Video Specialist leaving it out of every script.
  8. How to decide: questions to ask a clinic; when to see a dermatologist; who a simple daily serum suits.
  9. FAQ: Is a PDRN serum as good as Rejuran? (They are not comparable; one is a cosmetic, the other a procedure.) Can I use a PDRN serum after microneedling? (Ask your provider.) Is at-home microneedling safe? (It carries risk; professional guidance first.) How much does a salmon DNA facial cost? (Range from sourced prices.)
- Wording never to use: "absorbs deeper", "boosts absorption", "clinic results at home", "needle-free Rejuran", "alternative to injections", any multiple such as "40x".
- Internal links: Bay Area page, `/pages/pdrn-ingredient-report`, `/blogs/journal/salmon-dna-for-your-face-what-pdrn-really-does-and-what-it-cant`, `/blogs/journal/how-to-use-pdrn-serum-and-what-to-pair-it-with`, product page.

A paid read-through of this article and the Bay Area page by a licensed esthetician, nurse or dermatologist is worth considering, credited by real name only with their written permission (cost in the owner table). Without one, the pages carry no professional's name and no "reviewed by" line.

### 4.4 The PDRN Index (city data story): search spec only

The PR Manager and AI Citation Strategist will shape the story; this is where it lives on the site and how the data must be handled so the page is not thin or misleading. No Trends data is in hand, so there are no numbers here.

- URL: `/pages/pdrn-index`
- Title (40, total 56): `PDRN Index: US Metros by Search Interest`
- H1: The PDRN Index: Which US Metros Search Most for PDRN and Microneedling
- Method, to be printed on the page:
  1. Google Trends, United States, past 12 months, web search, metro view.
  2. Round three, the Content Creator's method replaces mine: PDRN and microneedling, each exported alone, in two pulls on different days (Dec 18 and Dec 22 in the reconciled schedule). Two separate rankings, one per term, and no blended or averaged score. Rejuran and salmon DNA facial are exported too, but reported only if Trends returns metro data for them. Say whether the topic or the bare term was used.
  3. Record both export dates and keep the CSV files; link or attach them so anyone can check.
  4. State plainly that Trends gives a relative index from 0 to 100 (interest as a share of all searches in that metro), not a number of searches, and that small metros can score high on little data. How Trends scales metro data and treats low-volume places is to be checked against Google's help page during the first export.
  5. The page reports whatever the data shows, including if the Bay Area is not near the top. Refresh quarterly.
- Template tables (empty until the exports exist), one per term: rank, metro, index on pull 1, index on pull 2.
- Markup: Article + Dataset (name, description, date, the CSV as the distribution).
- Links: to the Bay Area page and article M when they exist. They link back.
- Published in January, with the press wave, if two clean pulls exist. Only the export itself happens in the window.

### 4.5 How this fits the schedule

Set out in section 3 and in part 07 section 2. In short: none of the city or microneedling work publishes in the window. The only step before Dec 27 is the owner's Trends export. The Bay Area page, article M and the PDRN Index are January work, each behind its own gate (research complete; the stamp answer; two clean pulls). Nothing in the window is displaced by them.

---

## 5. What needs the owner's yes, with cost

All costs are estimates. No paid tool or service is required for anything in this part.

| # | Decision | Cost | Why it needs a yes |
|---|----------|------|--------------------|
| 1 | Publish the 10 new titles and descriptions | $0, about 45 min | Changes what shows in search results for every key page |
| 2 | Replace the main menu and add the footer columns | $0, about 20 min | Visible site change |
| 3 | Add the 404 redirect and fix the three dead links | $0, about 15 min | None beyond approval |
| 4 | Check in Judge.me, on Dec 14, how each of the 621 reviews arrived (verified buyer, imported, typed in), for this product, and the average rating | $0, about 10 to 20 min | Until answered: no rating markup, no "Results" in the menu, no link to `/pages/real-results`. If the reviews cannot be documented, the count should come down the same day: displaying them is a fake-review risk under FTC and Canadian rules, not only a markup question |
| 5 | Supply the facts for the JSON-LD placeholders: SKU, barcode if any, image URLs, dispatch and transit days, who pays return postage, any conditions on free shipping and the 90-day guarantee | $0, about 20 min | Facts only the owner has |
| 6 | Paste the JSON-LD on the product page (no rating, no 1%, no FAQPage block), and turn Judge.me's own rating markup off until item 4 is answered | $0 if done in the theme editor with Claude and Shopify connected. A developer would cost roughly $50 to $150 (estimate) if the template is locked inside a page builder. A Judge.me plan change may be needed for its rich-snippet setting: price not verified | Theme code change on the only product page |
| 7 | June articles and drafts, as set out in 1.5 (revised in round two): paste two drafts into their June URLs, publish the retinol draft and redirect the June retinol article to it, and unpublish and redirect four June articles (`what-is-salmon-dna-pdrn`, `best-serum-dry-irritated-skin-review`, `our-story`, `dave-nicole-glassier-skin-story`). 27 articles become 22 | $0, about 2 to 3 hours (less than round one, because the drafts already exist) | Removes published content, and retires two of the founders' own tellings of their story in favour of `why-we-built-glassier-skin` |
| 8 | Settled in round two: the draft handles are confirmed. No action | $0 | None |
| 9 | Delete the empty `/blogs/news` blog; hide or delete `/collections/frontpage` and `/collections/the-glass-skin-routine` | $0, about 20 min | Deleting is not reversible; the collections may be used by the home page or by ads |
| 10 | Publish on the reconciled schedule in section 3 and part 07 section 2: the Content Creator's two articles on Dec 17 and Dec 22, the second only if gate 1 is cleared | $0 in tools; about 30 min of reading each plus 20 min opening the outbound links | Every outbound link and the sentence it supports must be opened and confirmed by a person first |
| 11 | Confirm with the manufacturer what "1% PDRN (10,000 ppm)" on the pack refers to (pure PDRN or an ingredient solution), plus the period after opening, scent, allergen statement and amount per use | $0, one email to the manufacturer, sent Dec 14 | This is gate 1. Until it is answered in writing, "1%" stays out of the product title, every description and the JSON-LD, and the label guide and article A do not publish. If the 1% is a solution figure, the disclosure angle has to be worded differently |
| 12 | Connect Google Search Console and Bing Webmaster Tools and submit the sitemap | $0, about 30 min | Needs the owner's Google account and domain verification |
| 13 | Optional: theme edit so the title suffix reads " | Glassier Skin" instead of capitals | $0, about 10 min on a duplicated theme | Theme code change; purely cosmetic |
| 14 | Change the home page copy the brief flags ("repairs... rebuilds your skin barrier from within", "clinically studied. independently verified.", "8 forms of hyaluronic acid", "Replaces your entire routine") | $0, about 30 min | Not strictly a search fix, but the new titles, descriptions and markup point more searchers at a page carrying claims a cosmetic cannot make. The owner decides the replacement wording |

**New in round two:**

| # | Decision | Cost | Why it needs a yes |
|---|----------|------|--------------------|
| 15 | Round three: accept the Reality Checker's reconciled schedule. In the window, this part is the plumbing (Dec 14 to 16) plus the Content Creator's two articles. All six of my own articles, article M, the Bay Area page and the PDRN Index move to January; article D is not created | $0. Brings this part's share of the window to about 8 to 10 hours of site fixes (estimate) | Almost everything I proposed to publish leaves the two-week window |
| 16 | January: publish the Bay Area page, on condition that the research is done first: at least eight clinic prices, the FDA position and the California board rules, each opened, linked and dated | $0 in tools; plan about 6 hours of research and writing, then 1 hour of owner review (estimate) | Names real clinics and their prices, and states regulatory facts. It must be right, and it will mostly bring clinic shoppers, not serum buyers |
| 17 | January, and only after item 18 is answered: publish article M (PDRN serum vs salmon DNA facial vs Rejuran) | $0 in tools; about 4 hours including owner review (estimate) | Touches procedures and at-home needling, the highest-risk subject in this plan for claims |
| 18 | State what the micro-stamp is: whether it pierces skin, needle length if any, the manufacturer's directions and warnings | $0, one email to the supplier | Until this is answered the stamp is left out of article M, the routine guide description and the image alt text. If it pierces skin, how it is described and marketed needs a separate regulatory look before any page mentions it |
| 19 | Export Google Trends data (US, 12 months, by metro): PDRN and microneedling each alone, in two pulls (Dec 18 and Dec 22), plus Rejuran and salmon DNA facial, and keep the CSV files | $0, about 1 hour across both pulls | Needed for the PDRN Index. I cannot export it, and no numbers will be invented. The Index reports what the data shows, including if the Bay Area is not near the top |
| 20 | Withdrawn in round three. No go-ahead is asked for metro pages two to five. The owner decides on a second page, if any, after about eight weeks of Search Console data on the first | $0 | None now |
| 21 | Optional: a paid read-through of article M and the Bay Area page by a licensed esthetician, nurse or dermatologist, credited by name only with written permission | Roughly $150 to $500 for both pages (estimate; rates vary widely and I have not obtained a quote) | Paid, and puts a real professional's name on the site |
| 22 | Not optional, and due Dec 14: did the serum ever sell at the compare-at prices ($149.99, $299.98, $449.97, $599.96)? Prove them from order history or remove them and any percent-off badges. No Google Merchant Center connection until this is done | $0 | A "was" price the product never sold at is a pricing-claim risk under FTC and Competition Bureau rules, the store is Canadian, and better titles send more searchers to it. Not marked up in the JSON-LD either way |
| 23 | Settled: the owner's decision is "10 peptides". No action, except one visible line on the product page explaining that Tripeptide-1 appears plain and as Copper Tripeptide-1 and is counted once | $0 | None |
| 24 | Dec 16: a claims read of the nine live pages this plan links to (four "7 reasons" pages, ingredient report, real results, about, routine guide, product page) and of the three drafts, and fix what it finds | $0, about 3 hours (the Reality Checker's estimate) | Nobody on the team has read their body copy, and the new menu and links send more visitors to them |

Also needed from whoever runs the session: myglassierskin.com, the FDA and California board sites, and clinic sites have to be reachable from the session (allowed network domains) before I can do or check any of the research above from here.

## Sources read

- Brief: `/home/user/dahl-media-war-room/agency-jobs/glassier-skin/2026-12-13-organic-traffic-two-weeks/brief.md`
- Audit: `/home/user/dahl-media-war-room/web-work/web-report.md` and `/home/user/dahl-media-war-room/web-work/web-report.html`
- Round two: `/home/user/dahl-media-war-room/agency-jobs/glassier-skin/2026-12-13-organic-traffic-two-weeks/round2.md` (confirmed URLs, prices and the owner's direction). I read the coordinator's summaries of the other parts, not the parts themselves.
- Round three: `/home/user/dahl-media-war-room/agency-jobs/glassier-skin/2026-12-13-organic-traffic-two-weeks/parts/07-testing-reality-checker.md`, read in full. Every fix naming part 01 is applied, with one wording change (the ingredient report title, shortened by one character to stay under 60).
- Round two web search on Bay Area treatment prices: summaries only, pages not opened, so no figure from it is stated as fact. Leads to verify: a [Fresha San Francisco microneedling listing](https://www.fresha.com/lp/en/tt/microneedling/in/us-san-francisco/jackson-square), [SF Cosmetic Surgery's salmon facial page](https://www.sfcosmeticsurgery.com/salmon-sperm-facial), [LaserAway's Rejuran cost page](https://www.laseraway.com/faqs/skin-rejuvenation/how-much-does-rejuran-salmon-dna-cost/), and an existing competitor cost guide from [EvenSkyn](https://www.evenskyn.com/pages/pdrn-microneedling).
- Round one web search results (summaries only; the pages themselves could not be opened from this session): [EvenSkyn, best PDRN serums and creams 2026](https://www.evenskyn.com/blogs/skin-beautyarticles/best-pdrn-serums-and-creams-2026), [BestReviews, best PDRN serums](https://bestreviews.com/beauty-and-personal-care/skin-care/best-pdrn-serums)
