# Part 07: Reality check on the whole plan (Testing Reality Checker)

Reviewed 2026-12-13. Read in full: brief.md, round2.md, parts 01 to 06.

## Verdict

**NEEDS WORK. Not ready to run as written.** The new copy is mostly disciplined on cosmetic claims, but the six parts do not agree on one schedule, several pieces publish a fact before it is known, and the real workload is about double what two founders can do.
**Do this instead:** spend Dec 14 to 16 on the owner facts, the live claims and the plumbing, publish two articles and two videos in the window, and move press, the city pages and everything else to January. Expect organic search to stay close to zero on Dec 27.

## What I checked and what I could not

- I read every part line by line. I did not open the live site, the three unpublished drafts, any outside source, Reddit, YouTube or any regulator page. Nothing in this review confirms a fact about the outside world.
- Where I describe a rule (Google, YouTube, Reddit, FTC, Canada), it is my understanding of the rule, not legal advice. The items marked "confirm" need a person to open the source.
- Owner decision applied throughout: the claim is **"10 peptides"**. The label lists eleven peptide names because Tripeptide-1 appears plain and bound to copper (Copper Tripeptide-1) and the pair is counted once. Every "peptides with no number" and every "10 versus 11 unsettled" in parts 01 to 06 is out of date on this point only.

---

## 1. The fixes that matter, most serious first

### Fix 1. Four live facts are unproven and the plan sends more people to them (owner; parts 01, 02, 04)

These are on the site today. Every title, menu link, video and pitch in the plan increases the number of people who see them.

| Live item | Why it is a problem | Where the plan makes it worse | Exact change |
|---|---|---|---|
| "621 Reviews" widget, against 3 orders in 90 days | If the reviews were imported, written or carried over from another product, displaying them is a fake-review problem under the FTC's consumer review rule and Canada's Competition Act, not only a markup problem | Part 01 section 1.3 adds "Results" to the main menu and links "customer results" from the product page; keyword map row 2 gives "glassier skin reviews; is glassier skin legit" to `/pages/real-results`; part 02 prompt 3 wants "reviews visible in the page text" | Owner checks in Judge.me on Dec 14 how each review arrived. Until answered: leave "Results" out of the menu, add no link to `/pages/real-results`, no rating markup. If the reviews cannot be documented, hide the count the same day |
| Compare-at prices $149.99, $299.98, $449.97, $599.96 shown as "was" prices | A "was" price the product never sold at is a pricing claim risk (FTC former-price guides; Competition Act ordinary-price rules, and the store is Canadian) | Part 02 section 5 and part 04 section 4 item 7 connect Google Merchant Center on Dec 17 to 18. As I understand Shopify's Google app, it sends the compare-at price to Google as the regular price and the live price as a sale price. That would publish the "was" price to Google Shopping. Confirm in the feed preview | Part 01 owner item 22 treats this as optional. It is not: decide on Dec 14. No Merchant Center connection until the compare-at prices are either proven or removed |
| Registered-trademark symbol on the product title | Using the symbol without a registration is a false statement of legal status. The name is also one letter from Glossier | Part 02 fact sheet section "Not to be confused with" and the Organization markup `disambiguatingDescription` both name "Glossier, Inc."; part 04 pushes the name to 25 outlets | Owner supplies the registration number or removes the symbol before the fact sheet goes live. Keep the "not affiliated" sentence on the fact sheet only; take "Not affiliated with Glossier, Inc." out of the JSON-LD |
| Free micro-stamp set, with an archived "absorb up to 40x deeper" claim | If it pierces skin it may be a medical device in the US and Canada, and it turns every "see a professional first" line in the plan into a contradiction | See fix 5 | Owner answers what it is on Dec 14. No new copy mentions it until then |

Also unread by anyone on the team: the body copy of the pages that take most of today's traffic. Part 01 says "I have not read the body of any article" and wrote only titles and descriptions for `/pages/pdrn-ingredient-report` (147 sessions), `/pages/busy-professionals` (143), `/pages/busy-moms` (96), `/pages/sensitive-skin` (95), `/pages/women-in-their-40s` (51), `/pages/real-results`, `/pages/about`, `/pages/routine-guide`, the product page and the 20 November articles. The home page claims are listed for removal; these pages are not checked at all. **Add a claims read of those nine pages to Dec 16, before any new title or link points at them.**

### Fix 2. "1% PDRN (10,000 ppm)" is published in new places before anyone knows what it refers to (parts 01, 02, 05)

Parts 03, 04 and 06 gate it properly. These do not:

| Part and place | Words | Change |
|---|---|---|
| 01, section 1.2, Product title | "Salmon DNA PDRN Serum, 1% PDRN, 100 mL" | Until the manufacturer answers in writing: `Salmon DNA PDRN Serum, 100 mL, Korean-Made` (42 characters) |
| 01, section 1.2, Product description | "Salmon DNA PDRN serum with 1% PDRN (10,000 ppm), niacinamide and peptides." | "Salmon DNA PDRN serum with niacinamide and 10 peptides. 100 mL, no added fragrance, free shipping, 90-day money-back guarantee." Add the 1% back after the answer |
| 01, section 1.2, Home description | "1% PDRN on the label" | Drop until answered |
| 01, section 1.2, pdrn-ingredient-report title | "PDRN Ingredient Report: Our 1% PDRN Serum" | `PDRN Ingredient Report: What Is in Our Serum` until answered |
| 01, section 1.2, women-in-their-40s and busy-professionals descriptions | "one Korean serum with 1% PDRN", "1% PDRN on the label" | Drop the figure until answered |
| 01, section 1.8, JSON-LD `description` and `additionalProperty` | "with 1% PDRN (10,000 ppm) from salmon DNA"; "PDRN concentration stated on packaging" | Remove both until answered. Also change "peptides including copper tripeptide-1" to "10 peptides including copper tripeptide-1" |
| 02, section 2, fact sheet first paragraph, Quick facts, Concentration | "The packaging states 1% PDRN (10,000 ppm)." with a bracket for the manufacturer's sentence | The page must not go live with the bracket open. If the answer has not come, the fact sheet waits |
| 02, section 3, Q1 and its JSON-LD; section 4 Organization `description` | "The packaging states 1% PDRN (10,000 ppm)." | Same gate |
| 05, section 1, channel description | "with 1% PDRN (10,000 ppm) stated on the packaging" | Remove the clause until answered |
| 05, section 3, Short 5 and Short 11 captions; pinned comment 3 | "We make a 1% PDRN serum."; "Ours states 1%."; "(We make a 1% PDRN serum.)" | Already listed as gated in part 05 owner item 3; confirm the captions are held too |

If the answer is "a solution", the disclosed-concentration angle in parts 03, 04 and 05 has to be reworded before anything goes out. That is the single largest unknown in the plan.

### Fix 3. There is no single schedule; three parts follow dates the SEO part has already abandoned (parts 01, 03, 05, 06)

Part 01 section 3 re-cut its schedule in round two: A, B and F moved to Jan 4, 7 and 11, and D is "not created". Parts 03, 05 and 06 still use the round-one dates.

| Part and place | Words | Problem |
|---|---|---|
| 03, section 3, Dec 15 | "**SEO-A:** Which PDRN Serums State Their PDRN Percent? (gate 1)" | Part 01 now says Jan 4 |
| 03, section 3, Dec 17, 21, 26 | "SEO-B", "SEO-D: PDRN Serum After 40: What to Expect", "SEO-F" | Part 01: B is Jan 7, D is "not published separately", F is Jan 11 |
| 03, section 2, Article B header | "Boundary with the SEO Specialist's Dec 21 article 'PDRN Serum After 40'" | That article does not exist |
| 03, section 5, Posts 7, 11, 12 | "The honest version is in the Journal"; "Plain answers..."; "Two weeks of plain guides: ... PDRN after 40, and the questions people ask first" | Point to articles that will not be live |
| 05, section 2 table, Video 5 | `https://myglassierskin.com/blogs/journal/pdrn-serum-after-40` | Dead link. Part 01: "URL (not created)" |
| 05, section 2 table, Video 6 | `https://myglassierskin.com/blogs/journal/pdrn-serum-faq` "New, Dec 26" | Not live until Jan 11 |
| 05, section 2 table, Video 3 | `.../pdrn-serum-concentration-which-brands-disclose` "New, Dec 15" | Not live until Jan 4. Part 03 embeds Video 3 in `/blogs/journal/how-to-read-a-pdrn-serum-label` instead |
| 05, section 4 | "SEO Specialist: A Dec 15, B Dec 17, C Dec 19, D Dec 21, E Dec 23, F Dec 26" | Out of date; breaks part 05's own rule "A video never publishes before its article is live" |
| 06, section 2 table | "SEO A ... (Dec 15)", "SEO D, `pdrn-serum-after-40` (Dec 21)", "SEO D owns 'PDRN after 40'" | Out of date |
| 01, section 3, "Links back into the six" | "to article D from `/pages/women-in-their-40s`" | Part 01 contradicts itself: D is not created |
| 01 section 3 against 03 section 3 | 01: routine-after-40 on Dec 15, label article Dec 21. 03: label guide Dec 16, routine rewrite Dec 22 | Opposite order for the same two articles |

**Change:** the schedule in section 2 of this file replaces part 01 section 3, part 03 section 3, part 05 section 4 and part 06 section 3 for dates. Video descriptions link only to URLs that are live on upload day.

### Fix 4. The June articles are handled two different ways (parts 01, 03, 05, 06)

| Article | Part 01 section 1.5 | Part 03 | Decision |
|---|---|---|---|
| `what-is-salmon-dna-pdrn` | "Unpublish and redirect" to the November article | Section 3, Dec 16: "Rewrite /blogs/journal/what-is-salmon-dna-pdrn in place" | **Part 01.** Redirect. Part 05 Video 1 description and "Read the full written guide" link change to `salmon-dna-for-your-face-what-pdrn-really-does-and-what-it-cant`. Part 06's FAQ additions go on that article |
| `retinol-skin-barrier-damage-fix` | "publish the draft, unpublish the June article, redirect old to new" | Brief F: "The SEO Specialist's decision is to rewrite in place and keep the URL" | **Part 01.** Part 03's statement is wrong as of round two. The old handle carries the claim |
| `3-step-korean-skincare-routine` | Paste the draft `3-step-korean-skincare-routine-simple` in place; the Content Creator's article is separate and "needs 'after 40'" in title and H1 | Section 2: Article B "is that rewrite"; delete the draft | **Part 01.** Paste the draft at the June URL. Publish Article B at a new URL, `/blogs/journal/korean-skincare-routine-after-40`, with part 03's alternative title "Korean Skincare Routine After 40: 3 Steps" (41). Part 03's email link and Video 5's link change to match |
| `our-story`, `dave-nicole-glassier-skin-story` | Both redirect to `why-we-built-glassier-skin` | Section 3, Dec 20: "Merge /blogs/journal/our-story into the one founder story and redirect; rewrite the founder story" | **Part 01.** Do not carry over "repaired her barrier" |
| `what-is-glass-skin-how-to-get-it`, `best-serum-dry-irritated-skin-review` | Paste draft in place; redirect to `skincare-routine-for-dry-skin` | Same | Agreed |

Condition on all three drafts: **nobody on the team has read them.** Each needs a claims read before it is pasted or published.

### Fix 5. The micro-stamp appears in publishable copy while "left out everywhere" is the stated rule (parts 01, 02, 03)

| Part and place | Words | Change |
|---|---|---|
| 03, Article B, "What should you leave out?" | "Our serum ships with a micro-stamp set. It is optional and is not one of the three steps. We make no claim that it helps a serum absorb. Do not use it on irritated or broken skin, or on skin that is using a prescription retinoid, and if you are considering any needling tool, speak to a dermatologist first." | Delete the paragraph. It gives use instructions for a tool nobody has identified and implies it is a needling tool. Keep the last sentence about sensitive skin |
| 02, fact sheet, Quick facts; "Guarantee, shipping and returns"; Q10 and its JSON-LD | "Included: A free micro-stamp set with every order"; "Every order includes a free micro-stamp set." | Remove from all four places until the owner says what it is |
| 01, section 1.8 notes, alt text pattern | "micro-stamp set included with the serum" | Part 01 owner item 18 says the stamp is left out of alt text. Follow item 18 |
| 01, article F outline item 9 | "What is the micro-stamp set and do I have to use it?" | Stays gated (January) |

### Fix 6. Unsupported statements written as fact in copy meant to be published (parts 02, 03, 04, 05, 06)

| Part and place | Words | Problem | Change |
|---|---|---|---|
| 05, Video 1 hook | "it's in half the Korean serums launching right now" | Invented statistic | "and it's showing up in a lot of Korean serums" |
| 05, Video 7 beat 1:40, description, Short 14, pinned comment | "about $200 to $900 per session" | From search summaries. Part 03 Brief G says the $200 to $500 figure from the same SkinCeuticals page "is about injections, and must not be used". Part 05 asks for five clinic pages; parts 01 and 03 ask for eight | Video 7 and Shorts 13 and 14 leave the window (fix 8). When made: the range comes from the Bay Area table or a national table of eight opened pages, or no figure is said |
| 05, Video 3 script, hook | "This serum says PDRN on the front. This one does too. One of them tells you how much is inside. The other one doesn't" | Shows a second box. If it is a real competitor, this is a comparative claim, and part 01 notes the sources conflict on Medicube | Use an unbranded prop, or a competitor box only after its own listing is opened and dated |
| 05, Video 6 thumbnail | "a large red circle-slash over a cluster of five different serum bottles" | Disparages identifiable competitor products | Unbranded bottles only |
| 05, Video 3 script; 03, Article A | "Korean skincare loves to state amounts in ppm ... because the numbers look big"; "Brands often choose ppm because the number is bigger and looks more impressive." | States other brands' motive as fact | "A ppm figure looks bigger than the same amount in percent" |
| 05 scripts; 04 Pitch B; 06 founder post 1 | "My wife Nicole and I"; "with my husband Dave"; "My husband Dave and I"; part 04 target 25 "a couple who cut a long routine to one bottle" | The brief says "Founders Dave and Nicole Dahl" and nothing about a marriage or their own routine. Part 04 press release: "founded by Canadians" | Owner confirms each. Cheap, but it must be true before filming |
| 02, section 3, Q2 and JSON-LD | "which sits in the range that brands publish when they publish a number at all. Several PDRN serums state no amount." | No opened source. It also disagrees with part 03 Article A's own FAQ ("Whether that is 'a lot' depends on what you compare it with") | Replace Q2 with Article A's FAQ answer so the site says one thing |
| 02, section 2 fact sheet competitor table; Q6 and JSON-LD | "Competitor prices are approximate, taken from third-party listings in December 2026"; "roughly level with Medicube's 30 mL PDRN serum at about $24, above The INKEY List at about $0.60 per mL, and well below Medik8 Exo-PDRN at about $3.20" | Nobody read a listing in December 2026; these are the brief's estimates. Q6 puts competitor prices into markup on the product page | Remove the competitor table from the fact sheet and drop Q6. The cross-brand comparison lives on one page (the Jan 4 label check), with each brand's own listing opened and dated |
| 02, section 2, ingredient list heading | "Full ingredient list (INCI), as printed on the bottle" | It was read from the store record, not the bottle, and shows "PDRN" where a printed INCI list would normally show a name such as Sodium DNA | Owner reads it against the physical bottle. Add one line: "The label lists eleven peptide names; Tripeptide-1 appears both plain and as Copper Tripeptide-1, which we count once, so we say 10 peptides." Without that line, readers and AI engines will count eleven |
| 03, Articles A and B, 13 outbound links | "A 2025 review in the journal Biomolecules ... between 50 and 1,500 kilodaltons"; "In a 12-week study published in Dermatologic Surgery, a moisturizer with 5% niacinamide improved the appearance of fine lines, uneven tone and blotchiness"; AAD "the two most effective anti-aging products you can buy" | Part 03 section 8: "I could not open any of these pages". Publishing citations nobody opened is not acceptable | No article goes live until a person opens every link and confirms the sentence. Remove any sentence that cannot be confirmed |
| 04, press release paragraph 2 | "moved from Korean skincare into North American stores over the past two years"; "Shoppers comparing PDRN serums often find the ingredient named on the front of the pack with no amount given." | First has no source. Second rests on one competitor's unopened article | Cut the first. Hold the second until the Jan 4 label check exists and cite that |
| 04, Pitch A | "where most of the serums in your list are 30 mL" | Unverified per article | Fill by hand only after reading the article |
| 06, comment A; founder post 2 point 2 | "dermatologists who've written about it say"; "dermatologists point out that the fragments are large" | Unnamed dermatologists, from a search excerpt | "Published reviews note" only after the source is opened, or cut |
| 06, comment E | "This was me a few years ago"; "made more difference for me than any serum" | Personal history written for the founder | Only if true, in her words |

Amount per use and bottle life are stated three ways. Part 02 (store record): "press 5 to 10 drops", "roughly three to six months". Part 03 Article A and Post 6: "About 1 mL for face and neck", "roughly seven weeks; once a day, roughly three months". Part 05 Video 2: "One to two pumps or about half a dropper". Part 01 article C: "Do not print a number of months until the owner supplies the amount per use." **Change:** the owner states the dispenser type and the label directions; every part then uses the label directions. Until then no duration is printed.

### Fix 7. Press and seeding cannot start Dec 15, and the pitch emails need changes (part 04)

- Part 04's summary says "no journalist should be sent to the site until three things are settled". Its day-by-day then says "Dec 15 (Tue): press page drafted. First pitches: Pitch A to targets 1 to 5 and 8". A Korean manufacturer will not answer in writing in one day, and part 04 itself calls this "the slowest pitching fortnight of the year". **Change:** no pitches, podcast pitches or seeding messages in the window. One wave on Jan 5 to 7, when the fact sheet and the label check page are live.
- Seeding: part 04 asks for "30 full-size bottles"; part 02 owner item 12 says "Suggest a cap of 5 parcels". For a store with 3 orders in 90 days, **start with 5 in January**, after the stamp and review questions are closed.
- Anti-spam: pitches A and B and the creator message are commercial messages sent from Canada. Seven of the 25 targets and "at least 5" creators are Canadian. As I understand CASL, relying on a published business address still requires the sender's name, a mailing address and a simple way to opt out in the message, and messages to social accounts count. **Change:** add a mailing address and the line "Reply 'no thanks' and I won't write again" to pitches A and B and the creator message; email only addresses the person publishes for work; no DMs to Canadian creators without that. Pitch C answers a request and needs no change. Confirm with counsel.
- Part 02 owner item 9: the store's account email is a free webmail address under another business name. Set up a domain address before any pitch.
- Part 04 section 4 item 3, `/pages/press`, has no place in part 01's menu or footer. Add it to the footer "Guides" column when it exists.
- What part 04 gets right and should keep: no paid links, wire links carry no ranking value, disclosure wording for gifts, `rel="sponsored"` on gifted reviews, no review asked in exchange for product.

### Fix 8. The workload is about double the stated figure (part 03, and every part)

Part 03 section 3: "roughly 50 to 65 founder hours". That sum covers videos, Reddit, site fixes and article review only. Adding the parts' own estimates that it leaves out:

| Work | Hours (the parts' own estimates) |
|---|---|
| Videos, six long and twelve Shorts (05) | 26 to 33 |
| Reddit, plus draft review and one posting day (06) | 10 to 13 |
| Site fixes (01 section 1) | 8 to 10 |
| Owner review of six to eight articles (01, 03) | 6 to 16 |
| Bay Area page and article M (01) | 9 to 11 |
| Press: pitches, daily request scanning, podcast pitching, eleven profiles and listings, label check, press page (04). Seeding logistics are not estimated by part 04 | about 27 to 30 |
| AI citation: fact sheet, answer blocks, markup, three test runs, Trends export (02), duplicates removed | about 5 |
| Social posts, email, link check (03) | about 3 |
| **Total** | **about 95 to 120** |

That is my sum of estimates, with rough removal of overlaps. Two founders with another business to run, in a fortnight that contains Dec 24 to 26, can realistically give **25 to 30 hours between them**. The schedule in section 2 fits that.

**Cut list, first to go at the top. Stop cutting when the hours fit.**

1. Paid wire release, Chamber membership, Trustpilot, Thingtesting, the Canadian directories, Discord, the Facebook group, Quora, comments on other creators' YouTube videos.
2. All pitching, podcast pitching and journalist-request scanning in the window. One wave Jan 5 to 7.
3. Seeding 30 bottles. Five in January.
4. The Bay Area page, article M, Video 7, Shorts 13 and 14, and publication of the PDRN Index. January, when the data exists. Keep only the Trends export.
5. Part 01's articles C and E. January, with A, B and F. The window carries the two articles already written.
6. Videos 4, 5 and 6 and every Short beyond one per long video. Keep Video 1 and Video 3 (Video 2 if the 1% answer has not come).
7. The twelve daily social posts. Keep three, each tied to a piece that is live.
8. Reddit beyond 15 minutes a day.
9. FAQPage markup on the product page (see fix 9), the VideoObject metafield theme edit (paste the embed by hand), shortening the remaining 20 article titles.

Never cut: the owner facts, the live claims, the redirect, titles, menu, Search Console.

### Fix 9. Smaller policy points (parts 01, 02, 05, 06)

- **Metro pages (01 section 4.2, owner item 20; 03 Brief G; 02 section 7).** One Bay Area cost guide with eight opened clinic prices and the regulator's own wording is defensible. Part 01's "Go-ahead in principle for up to four more metro pages" with the URL pattern `/pages/pdrn-treatments-[metro]` is the shape of a doorway set for a store with no presence in any of those cities, whatever the safeguards. **Change:** approve one page, in January. No pre-approval of two to five. Decide after eight weeks of Search Console data.
- **Scaled content (03 "Just after the window": "Two new journal articles a week").** Twenty articles went live on one day in November and the site has 5 search sessions. More drafted articles are not what is missing. **Change:** no standing two-a-week commitment; each new article needs an owner fact or a table nobody else has.
- **FAQPage markup (02 section 3).** Google's FAQ guidelines exclude advertising use, and part 02 itself says to "expect no visual change in Google results". Q1, Q6 and Q10 state price, where to buy and the guarantee. **Change:** keep the visible questions on the product page; do not add the FAQPage block there. Q9 is assigned to three pages (`/pages/routine-guide`, `/pages/women-in-their-40s`, Article B): put it on one.
- **Product markup (01 section 1.8).** Fine without `aggregateRating`. Give the `brand` and `seller` the same `@id` values as part 02's Organization block; part 05's VideoObject `publisher` too.
- **Fact sheet title (02 section 2).** "Glassier Skin Facts: Serum, Price, Guarantee" breaks part 01 rule 1 ("Do not type 'Glassier Skin' in a title") and the 43-character limit. **Change:** `Brand Facts: Serum, Price, Guarantee` (36).
- **YouTube (05 section 1).** The altered-content rules and house rules are sound. Whether a brand's own channel must tick the paid-promotion box is unconfirmed, as part 05 says. Read the help text on the first upload.
- **Reddit (06 section 3).** Part 06 reports r/AsianBeauty's rules as "no business interactions are allowed", then plans a week of comments there and a modmail on Dec 20 that says "I've been commenting here this week without mentioning it." **Change:** send the modmail before the first comment in that subreddit and delete that sentence. Drop "to start earning the 20 in-subreddit comment karma its rules require": comment to help or not at all. The rest of part 06, including staying out of city subreddits and Nextdoor, is right.
- **Email (03 section 4).** Subject "What '1% PDRN' on our bottle actually means" is gated on fix 2. Consent and a compliant footer are flagged by part 03; the owner must say how the list was collected.
- **Ingredient list order in part 02 against the 1% rule.** Part 03 Article A tells readers that PDRN "sits right at that line". The store-record list puts "PDRN" fifth, above 1,2-Hexanediol and Butylene Glycol. A careful reader will ask how a 1% ingredient sits above the solvents. The manufacturer's answer should cover this.

### Smaller contradictions, with the decision

| Topic | Who says what | Decision |
|---|---|---|
| Bay Area page URL | 01: `/pages/pdrn-treatments-san-francisco-bay-area`. 03: `/blogs/journal/salmon-dna-pdrn-facial-san-francisco-bay-area` | Part 01's. It owns URLs |
| Bay Area page date | 01: Dec 26. 03: Dec 30. 02: "even if that is after Dec 27" | January, when eight prices and the FDA and California board pages have been opened |
| Bay Area research time | 02: 2 to 3 hours. 03: 3 to 4. 01: 4 to 6 | Plan for 6 |
| PDRN Index method | 01 and 02: four terms, each alone, average of four. 03: five terms in one comparison plus each alone, "two separate rankings and do not blend them", two pulls. 04: two terms, two pulls, average optional | Part 03's: PDRN and microneedling each exported alone, two pulls, two rankings, no blended score. Export Rejuran and salmon DNA facial as well but report them only if Trends returns metro data |
| PDRN Index title and refresh | 02: "The Glassier Skin PDRN Index [YEAR]", six months. 01: "PDRN Index: US Metros by Search Interest". 03 and 04: quarterly | Part 01's typed title (the theme adds the brand); quarterly |
| Label check page | 01: it is article A, Jan 4. 04: "the Content Creator writes it", built Dec 17 to 22. 03: "belongs in the SEO Specialist's Dec 15 article" | One page at part 01's URL, Jan 4. Nobody has claimed the writing: the owner assigns it |
| Which page owns "what 1% means" | 01 row 4b gives "10,000 ppm PDRN meaning" to the Content Creator's article, but its link words to the ingredient report are "what 1% PDRN means". 03 H1: "PDRN Serum Concentration Explained: What 1% (10,000 ppm) Means and How to Read a Label". 02 wants Q2 as that article's first paragraph | Ingredient report: this bottle. Label guide: any label. Change part 01's link words to "PDRN ingredient report". Change Article A's H1 to match its title: "How to Read a PDRN Serum Label: ppm vs %" |
| Video 3 embed | 05: SEO article A's slug. 03: the label guide | `/blogs/journal/how-to-read-a-pdrn-serum-label` |
| Number of videos | 03 summary: "six long videos". 05: seven long, fourteen Shorts; playlist still says "Shorts 1 to 12". 05 drops 5 and 6 first; 03 keeps 5 | Two long videos and two Shorts in the window |
| Vitamin C with the serum | 02 Q8: "some people use strong vitamin C at a different time of day". 05 Video 2 and Short 4: vitamin C then PDRN serum in the same morning | Use part 05's order and drop the copper sentence from Q8, or the reverse. One answer |
| Patch test | 05: "24 hours". 03: "for a few days" | Whatever the label directions say |
| Citation test | 02: 10 prompts, Dec 14, 21, 28. 03 calendar: "the Strategist's 20 buyer prompts", Dec 14, 21, 27 | 10 prompts. Dec 14, 21, 28 |
| Clinic treatments in the keyword map | 01 section 2: "Deliberately left out: ... anything about injections or clinical treatment", then rows 16 to 20 target them | Delete that phrase from the left-out list |
| Menu label | 01: "What Is PDRN" links to `/pages/pdrn-ingredient-report`, while the November article "owns the definition" | Label it "PDRN Report", or link the November article |

---

## 2. One reconciled schedule, Dec 14 to Dec 27

Cut list applied. About 28 to 30 founder hours in total (my estimate). Nothing is published, sent or posted without the owner's approval. "Gate 1" is the manufacturer's written answer on what the 1% refers to and the printed ingredient name.

| Day | What goes live or gets done | From part | Gated on |
|---|---|---|---|
| Mon Dec 14 | Email the manufacturer (1% basis, printed PDRN name, allergen statement, period after opening, what the stamp is). Check how the 621 reviews arrived. Decide compare-at prices and the trademark symbol. Connect Search Console and Bing, submit the sitemap, check the site is indexed at all. 404 redirect and the three dead links. Remove the four flagged home page claims. Baseline citation test, 10 prompts | 01 s1 fixes 1 to 3; 02 s6; 04 owner 1 to 3 | Nothing. This day unblocks the rest |
| Tue Dec 15 | Ten titles and descriptions, in the versions without "1%" and with "10 peptides". New menu and footer, without "Results". Product markup without rating and without the 1%. Unpublish and redirect four June articles: `what-is-salmon-dna-pdrn`, `best-serum-dry-irritated-skin-review`, `our-story`, `dave-nicole-glassier-skin-story` | 01 s1.2 to 1.5, 1.8 | Owner's yes. "Results" link and rating wait on the reviews answer |
| Wed Dec 16 | Claims read and one-heading fix on the nine unread live pages (four "7 reasons" pages, ingredient report, real results, about, routine guide, product page). Read the three drafts for claims, then paste two into the June URLs and publish the retinol draft with its redirect | 01 s1.5, 1.7; fix 1 above | Each draft passes a claims read. A draft that fails is not pasted; the June article is unpublished instead |
| Thu Dec 17 | **Article: "Korean Skincare Routine After 40: 3 Steps"** at `/blogs/journal/korean-skincare-routine-after-40`. Request indexing. Create and verify the YouTube channel; film Video 1. Open the Reddit account, read each community's rules, send the modmail | 03 Article B; 05 s1; 06 s3 | Six outbound links opened and confirmed; stamp paragraph deleted; "peptides" changed to "10 peptides"; the label-guide link removed until that article is live. Husband and wife wording confirmed before filming |
| Fri Dec 18 | **Fact sheet** at `/pages/glassier-skin-facts`, linked from footer, about and product pages. Organization, Brand and WebSite markup on the home page. LinkedIn company page. Google Trends export, first pull | 02 s2, s4; 04 s6 method per 03 Brief H | Gate 1; ingredient list read from the bottle; brackets filled; stamp lines and competitor table removed; trademark symbol settled. If gate 1 is open, the fact sheet waits and only the markup, LinkedIn and Trends happen |
| Sat Dec 19 | **Video 1: "What Is PDRN?"** embedded in `salmon-dna-for-your-face-what-pdrn-really-does-and-what-it-cant`. Short 1 | 05 s2 | "half the Korean serums" line replaced; channel description without the 1% unless gate 1 is cleared; owner approves the cut |
| Sun Dec 20 | Nothing | | |
| Mon Dec 21 | Citation test, week 1. First look at Search Console. Film Video 3 (or Video 2). Reddit founder post 1 on the founder's own profile | 02 s6; 05; 06 s4 | Video 3 only if gate 1 is cleared. Reddit post uses part 06's fallback sentence if it is not |
| Tue Dec 22 | **Article: "How to Read a PDRN Serum Label: ppm vs %"** at `/blogs/journal/how-to-read-a-pdrn-serum-label`. Request indexing. Trends export, second pull | 03 Article A | Gate 1; both placeholders filled; seven outbound links opened; amount per use from the label. If gate 1 is open, nothing publishes today |
| Wed Dec 23 | **Video 3: "1% PDRN? How to Read a PDRN Serum Label"** embedded in the label guide, with Short 5. If gate 1 is open: **Video 2: "How to Use a PDRN Serum"** embedded in the existing how-to article, with Short 3. The one email, 2:00 pm, only if both articles and Video 3 are live. Ingredient database submissions | 05 s2, s2a; 03 s4; 02 s5 | Video 3 and the email: gate 1, unbranded second box. Email: list consent and footer confirmed. Video 2: amount per use from the label. Databases: printed PDRN name and a photo of the list |
| Thu Dec 24 to Sat Dec 26 | Nothing | | |
| Sun Dec 27 | Fortnight review: sessions by source, pages indexed, impressions for the brand name, which gates are still open. Citation test week 2 on Dec 28 | 03 s3; 02 s6 | None |
| Dec 17 to 23, daily | Reddit: up to 15 minutes, comments only, no links, no product, r/AsianBeauty only after a written moderator reply. Up to three social posts, each on the day its article or video goes live | 06 s3; 03 s5 | First to cut if hours run short |

**January, in order:** Jan 4, the label check page (part 01 article A). Jan 5 to 7, one press wave with the release, plus the PDRN Index if two clean Trends pulls exist. Then part 01's articles C, E, F and B, Videos 2, 4, 5 and 6, five seeded bottles, the Bay Area page when its research is complete, and article M and Video 7 only after the stamp question is closed.

---

## 3. What needs the owner's yes or answer

De-duplicated across all six parts, ordered by what it unblocks. Costs are the parts' estimates unless marked mine.

### Answers (facts only the owner or the manufacturer has)

| # | Question | Unblocks | Cost |
|---|---|---|---|
| 1 | From the manufacturer, in writing: is the 1% (10,000 ppm) pure PDRN or a PDRN solution, by weight? What is PDRN called in the printed ingredient list? A specification sheet or certificate. May the manufacturer be named? Allergen statement, period after opening, species and origin | Label guide, Video 3, Shorts 5, 6, 11, the fact sheet, product title with 1%, the press release, database submissions, the label check page, the Reddit profile post, the email | $0, one email |
| 2 | The 621 reviews: how did each arrive (verified buyer, imported, typed in), for this product, and what is the average rating? | Rating markup, "Results" in the menu, Trustpilot and Judge.me public pages, any mention off-site. If they cannot be documented, the count comes down | $0, 10 to 20 minutes |
| 3 | The micro-stamp: does it pierce skin, needle length, the supplier's directions and warnings. Does it stay in every order? | Article M, Video 7, article F, the fact sheet line, seeded parcels, the brand's one position on at-home needling | $0 to answer. Regulatory adviser if it pierces skin: about $300 to $1,000 (part 03's rough estimate, unpriced) |
| 4 | Compare-at prices: did the serum ever sell at $149.99, $299.98, $449.97, $599.96? If not, remove them | Google Merchant Center, and every extra visitor the new titles bring | $0 |
| 5 | The registered-trademark symbol: registration number, or remove it. Approve "not affiliated with Glossier, Inc." on the fact sheet | Fact sheet, press wave | $0. Optional trademark lawyer, about $300 to $1,500 (part 02's estimate) |
| 6 | Has the product been notified to Health Canada as a cosmetic? | Canadian press and Canadian sales | $0 |
| 7 | Product and business facts: dispenser type and label directions (drops or pumps), scent, texture, guarantee conditions, who pays return postage, free-shipping conditions, dispatch and transit days, SKU, barcode, image URLs, founding year, city, on-sale date, social profile URLs. Whether Dave and Nicole are married and Canadian, as the scripts and release say | Product markup, fact sheet brackets, Videos 1 to 3, the release, articles C and F | $0, about 45 minutes (my estimate) |
| 8 | A contact email on the store's own domain | Fact sheet, profiles, every pitch | $0 to $8 a month (part 02's estimate) |
| 9 | The email list: how many people, and how consent was collected | The one email | $0. Sending tool fee unknown |

### Yeses (in the order of the schedule)

| # | Decision | Cost |
|---|---|---|
| 10 | Remove the flagged home page claims and fix anything the Dec 16 claims read finds on the nine live pages | $0, about 3 hours (my estimate) |
| 11 | Site plumbing: Search Console and Bing, the 404 redirect, ten titles and descriptions, menu and footer, Product markup without rating, the three stray URLs, one heading per page | $0, about 4 hours. A developer at about $50 to $150 only if the product template is locked (part 01's estimate) |
| 12 | June articles as part 01 section 1.5: four unpublished and redirected, two drafts pasted in place, the retinol draft published at its own URL. This retires two tellings of the founders' story and deletes drafts, which cannot be undone | $0, 2 to 3 hours |
| 13 | Publish the two written articles at the two URLs in the schedule, with the byline "By the Glassier Skin team (Dave and Nicole Dahl)" and no medical reviewer | $0, about 30 minutes of reading each plus 20 minutes opening links |
| 14 | Publish the fact sheet and the Organization markup, which puts the founders' names in public machine-readable data | $0, about 1 hour |
| 15 | YouTube: create the channel, both founders on camera as named founders, two long videos and two Shorts in the window, cosmetic language only, no AI-generated skin or product, altered-content box ticked for realistic AI footage | $0 in fees, about 8 to 9 hours. AI tool credits $0 to $50; optional microphone $20 to $60 (part 05's estimates) |
| 16 | Reddit: one disclosed founder account, 15 minutes a day, comments only, moderator permission first. No posting in city subreddits, Nextdoor or local Facebook groups. No paid Reddit services | $0, about 2 hours in the window |
| 17 | Google Trends export, two pulls, files kept. Accept that the Index reports whatever the data shows, including if the Bay Area is not near the top | $0, about 1 hour |
| 18 | Weekly citation test, 10 prompts on five engines | $0, 30 to 40 minutes a week |
| 19 | Send the one email on Dec 23, if its conditions are met | $0 if the current plan covers it |
| 20 | Up to three social posts; say which accounts exist | $0 |
| 21 | Press, for January: approve the release and rewrite the quote in your own words; one wave Jan 5 to 7 from a founder's address; one spokesperson. Wire release: recommended no | $0. Wire about $149 if wanted (part 04's estimate, unverified) |
| 22 | Seeding, for January: five bottles, asked first, with the disclosure note | Cost of five bottles plus about $10 to $25 postage each (part 02's estimate). Thirty bottles would be about $240 to $450 postage plus goods (part 04's estimate) |
| 23 | City direction, for January: one Bay Area cost guide, only with eight opened clinic prices and the FDA and California board wording; article M and Video 7 after the stamp answer; the PDRN Index page; the label check page. No go-ahead yet for metros two to five | $0 in fees; about 6 hours for the Bay Area page, 4 for article M, 3 to 4 for the Index, 4 to 5 for the label check. Optional professional read about $150 to $500 (parts 01 and 03) |
| 24 | Standing noes: no Wikipedia or Wikidata entry now, no app for llms.txt, no Chamber membership, no paid journalist-request tiers, no Google Business Profile | $0 |

---

## 4. Is the plan honest about results?

Mostly yes. No part promises a ranking, a view count or coverage, and parts 02, 04, 05 and 06 each say their own channel may return nothing in two weeks. Three things are still missing:

1. **Nobody says a number.** My estimate, not a forecast: on Dec 27, organic search sessions for the fortnight are likely to be in single digits or low tens; the brand name may return the site if Google has indexed it; a new YouTube channel may see tens of views per video; Reddit referrals will be single digits, as part 06 says. Sales from organic in the window: plan for none.
2. **Traffic is not the tightest constraint.** About 700 sessions a month produced 3 orders in 90 days and $164.49, which is an average order below the $79.99 single-bottle price. More visitors to a page that converts about one in several hundred will not change the business. The plan is about traffic because the brief asked for traffic; the owner should know this.
3. **Whether the site is indexed at all is unknown.** The brief records that a search for the brand returned nothing. If the home page is not in Google's index, that is the first finding of Dec 14 and changes the order of everything else.

What two honest weeks buy: the owner facts answered, no drug claims live, a site Google can list, two articles and two videos that say the same thing as the fact sheet, and a clean base for January.

---

## 5. Still unverified, and who should verify it

| What | Who |
|---|---|
| What the 1% refers to; the printed name of PDRN; the full printed ingredient list against the store record; "no added colorants and no drying alcohol" | Owner, with the manufacturer and the physical bottle |
| Where the 621 reviews came from | Owner, in Judge.me |
| What the micro-stamp is; whether a skin-piercing tool may be shipped with a cosmetic in the US and Canada | Owner, then a regulatory adviser |
| Whether the compare-at prices were ever charged | Owner, from Shopify order history |
| Trademark registration; the risk in the name's closeness to Glossier | Owner; a trademark lawyer if wanted |
| Health Canada cosmetic notification; US and Canadian label requirements | Owner; not checked by any part |
| Whether the site is indexed; the theme's title code; whether Judge.me or the theme already outputs Product or Organization markup; what `/llms.txt` contains | Coordinator, who can reach the site, on Dec 14 |
| The body copy of the nine live pages and the three drafts | Whoever does the Dec 16 claims read; I can do it if the text is put in this folder |
| Thirteen outbound links in Articles A and B and the sentence each supports, including the kilodalton range, the 5% and 12-week figures, and the AAD paraphrases | A person with a browser, before each article goes live |
| "Sodium DNA" and "Hydrolyzed DNA" as usual label names; "skip-care" as a Korean term | Content Creator, from an opened source, or cut |
| Every competitor price and "states no amount" statement, including the "7 of 16" figure from a competing brand's article | Whoever builds the Jan 4 label check, on each brand's own listing, dated |
| Clinic prices, including "$200 to $900" and the "$450" and "$350" leads; FDA status of PDRN injectables and of microneedling devices; California rules on who may perform microneedling | Whoever writes the Bay Area page, on the clinics' and regulators' own pages |
| How Google Trends scales metro data and treats low-volume places | Owner, during the first export, against Google's help page |
| YouTube's paid-promotion rule for a brand's own channel; whether description links are clickable on a new channel; handle availability | Owner, in YouTube Studio on the first upload |
| Subreddit rules, sizes and whether seven of the ten communities exist as described | Founder, on Reddit, before the first comment |
| Outlet bylines, mastheads, article titles, whether each outlet is active, wire and service prices, "about 250,000 monthly visitors" for 7x7 | Founder, before the January wave |
| Whether pitch emails and creator messages meet CASL and CAN-SPAM as written | Counsel, or the owner against the regulators' own guidance |
| That Shopify's Google app sends compare-at prices to Merchant Center | Owner, in the feed preview, before connecting |
| Every hour and dollar figure in all seven parts | Estimates. The owner will know after week one |

---

Testing Reality Checker, 2026-12-13. Re-check after the owner's answers to items 1 to 5 and after the Dec 16 claims read.
