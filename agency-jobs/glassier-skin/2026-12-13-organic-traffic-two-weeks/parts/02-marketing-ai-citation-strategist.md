# Part 02: AI citation (GEO/AEO) for Glassier Skin

Prepared 2026-12-13 for the plan window Dec 14 to Dec 27, 2026.

## Summary

Glassier Skin is currently invisible to AI answer engines: the brief records no web result for the brand, 5 search sessions in 30 days, and the model writing this had no knowledge of the brand before reading the brief. This part gives the owner the pieces that make the brand findable and quotable as an entity: 20 buyer prompts mapped to the page that should answer each, a full brand fact sheet page ready to publish, 10 answer blocks of 49 to 59 words with FAQPage JSON-LD, Organization, Brand and WebSite markup for the home page, a source-by-source off-site plan, an honest note on /llms.txt, and a 30 to 40 minute weekly citation test. Realistic expectation for two weeks: engines that search the live web (Perplexity, ChatGPT with search, Gemini, Google AI Overviews) can start answering brand-name prompts correctly once the pages are indexed; unbranded "best PDRN serum" prompts are won mostly through third-party roundups, Reddit and YouTube and will take longer, and nothing here can be promised. Three things were found that the owner must settle before publishing, because AI engines repeat inconsistencies: the store's ingredient list names 11 peptides while the packaging claim is 10; the brand name is one letter away from Glossier and will be auto-corrected by people and machines; and the per-mL price of a single bottle (about $0.80) is level with Medicube, not below it, so the honest value angle is bottle size, a stated concentration and the bundle price, not "cheapest".

## Round three: what changed after the Reality Checker's review

Where the summary above and this list differ, this list is current.

- "1% PDRN (10,000 ppm)" is held out of the fact sheet, answer block Q1, the home page markup and the lines given to PR and video, behind marked blanks, until the manufacturer answers in writing. The fact sheet does not go live before that.
- Every micro-stamp mention is removed from publishable copy.
- The competitor price table, answer block Q6 (per-mL comparison) and Q7 (bottle life) are withdrawn. Eight answer blocks remain. Brand comparisons live on one page, the label check, planned Jan 4.
- Q2 is replaced with the Content Creator's own FAQ answer so the site says one thing.
- The claim is "10 peptides" everywhere, with one explanatory line on the fact sheet.
- Amount per use is "5 to 10 drops" everywhere.
- No FAQPage markup on the product page; Q9 lives on one page.
- The schedule, the PDRN Index method and the Bay Area page follow the checker's reconciled plan.

## How this was researched, and its limits

- myglassierskin.com could not be opened from this work session (the host is outside the session's allowed network). The live pages, the theme's existing structured data and the content of /llms.txt were not seen. To check them, the site has to be allowed in the session's network settings.
- The product facts below that are not in the brief (the full ingredient list, bundle prices, directions, allergy note, guarantee wording) were read from the store's own product record through the Shopify connection on 2026-12-13, read-only. They are marked "store record".
- Competitor prices are the brief's third-party figures and are estimates. Competitor concentration notes come from a web search on 2026-12-13 and conflict between sources; they are estimates and are flagged as such.
- No AI engine was queried for a baseline. The baseline is the owner's first run of the weekly test in section 6, done before anything is published.
- Any statement about how AI engines choose sources is a point-in-time reading of third-party studies that disagree with each other. Engines change without notice.

---

## 1. The 20 buyer prompts, by intent, and the page that should be the cited answer

"Chance in two weeks" is a judgement, not a forecast: High means the brand is the only natural source; Low means third-party pages decide the answer.

### A. Brand and entity prompts (the ones the brand can actually win first)

| # | Prompt a buyer types | Page that should be cited | Status | Chance in two weeks (judgement) |
|---|---|---|---|---|
| 1 | "What is Glassier Skin?" / "Is Glassier Skin legit?" | Fact sheet, /pages/glassier-skin-facts | New, written in section 2 | High once indexed |
| 2 | "Glassier Skin PDRN serum ingredients" | Fact sheet (INCI section); second source /pages/pdrn-ingredient-report | New plus existing | High once indexed |
| 3 | "Glassier Skin serum reviews" | Product page, with reviews visible in the page text | Existing; needs Product markup from the SEO Specialist and the owner's confirmation of the review count | Medium |
| 4 | "Glassier Skin vs Medicube PDRN serum" | A comparison article (Content Creator); until it exists, the fact sheet price table | Needs article | Medium |
| 5 | "Is Glassier Skin the same as Glossier?" | Fact sheet, "Not to be confused with" section | New, written in section 2 | Medium; engines often silently correct the spelling |

### B. Concentration and label prompts (the disclosed-amount angle)

| # | Prompt | Page that should be cited | Status | Chance |
|---|---|---|---|---|
| 6 | "Best PDRN serum with disclosed concentration" | Comparison article: PDRN serums by stated amount and price per mL | Needs article | Low to medium; roundups dominate |
| 7 | "Is 1% PDRN a lot?" | An article with that exact title; answer block Q2 at the top | Needs article or a section in the existing PDRN how-to article | Medium; few pages answer this directly |
| 8 | "What does 10,000 ppm PDRN mean?" | Same article as 7 | Same | Medium |
| 9 | "Which PDRN serums say how much PDRN is in them?" | Comparison article, as 6 | Needs article | Low to medium |

### C. Value and size prompts

| # | Prompt | Page that should be cited | Status | Chance |
|---|---|---|---|---|
| 10 | "PDRN serum price per mL comparison" | Fact sheet price table; comparison article | New | Medium; few pages publish this table |
| 11 | "100 mL PDRN serum" / "large size PDRN serum" | Product page | Existing | Medium |
| 12 | "Is an $80 PDRN serum worth it?" | Fact sheet ("Price and price per mL" plus "What Glassier Skin does not claim") | New | Low |

### D. Routine and audience prompts

| # | Prompt | Page that should be cited | Status | Chance |
|---|---|---|---|---|
| 13 | "Simple Korean skincare routine for women over 40" | /pages/routine-guide, with answer block Q9; /pages/women-in-their-40s links to it | Existing, currently not linked from anywhere | Low |
| 14 | "Minimalist 3-step Korean skincare routine" | /pages/routine-guide | Existing | Low |
| 15 | "Fragrance-free PDRN serum for sensitive skin" | /pages/sensitive-skin, plus the fact sheet cautions | Existing; claims need a cosmetic-side check | Low to medium |
| 16 | "Korean serum with niacinamide, peptides and hyaluronic acid in one bottle" | Product page | Existing | Low to medium |

### E. Ingredient how-to and safety prompts

| # | Prompt | Page that should be cited | Status | Chance |
|---|---|---|---|---|
| 17 | "What is PDRN in skincare?" / "What is salmon DNA serum?" | Existing PDRN how-to article, with answer block Q3 | Existing | Low; a head term |
| 18 | "Can I use PDRN with niacinamide or retinol?" | Existing "PDRN vs niacinamide" article, with answer block Q8 | Existing | Low to medium |
| 19 | "Can I use salmon PDRN serum with a fish allergy?" / "Who should not use PDRN serum?" | Fact sheet, "Who should not use it"; answer block Q5 on the product page | New | Medium; few brands answer it plainly |
| 20 | "Is a PDRN serum the same as salmon DNA injections?" | A short section in the PDRN how-to article. The answer must stay cosmetic: a serum is a topical cosmetic that hydrates and conditions the look and feel of skin; injections are a clinic procedure, and the serum does not claim their results | Needs a section | Low to medium |

### Round-two update: the same prompts matched to pages the team has now confirmed or written

All journal URLs begin https://myglassierskin.com/blogs/journal/. Where this list differs from the tables above, this list wins.

| Prompts | Cited page, after the Reality Checker's reconciled schedule (round three) |
|---|---|
| 3 (reviews) | Held. No page is pointed at reviews, no link to /pages/real-results is added and no rating markup is used until the owner has checked in Judge.me how the 621 reviews arrived |
| 4 (Glassier vs Medicube), 6 and 9 (which serums state an amount), 10 (price per mL across brands) | The label check page, planned Jan 4 at the SEO Specialist's URL, with each brand's own listing opened and dated. It is the only page that compares brands. The fact sheet no longer carries a competitor table. Nothing answers these prompts inside the window |
| 7 and 8 (is 1% a lot, what 10,000 ppm means) | The label guide, /blogs/journal/how-to-read-a-pdrn-serum-label (Content Creator's Article A, planned Dec 22, gated on the manufacturer's answer). Its own FAQ answer is answer block Q2. The label video (Video 3) is embedded on it |
| 13 (routine after 40) | /blogs/journal/korean-skincare-routine-after-40 (Content Creator's Article B, planned Dec 17). Answer block Q9 goes on this page only |
| 14 (3-step routine) | /blogs/journal/3-step-korean-skincare-routine, once its calmer draft has passed a claims read and been pasted in (Dec 16) |
| 17 (what is PDRN) | /blogs/journal/salmon-dna-for-your-face-what-pdrn-really-does-and-what-it-cant. The June article what-is-salmon-dna-pdrn is unpublished and redirected to it. Answer block Q3 goes there |
| 18 (PDRN with niacinamide or retinol) | /blogs/journal/pdrn-vs-niacinamide-use-together, with answer block Q8. Second source: /blogs/journal/how-to-use-pdrn-serum-and-what-to-pair-it-with |
| 20 (serum versus injections) | /blogs/journal/salmon-dna-for-your-face-what-pdrn-really-does-and-what-it-cant. The one Bay Area page, if approved, is January |
| Answer block Q4 (how to use) | Product page only. Amount per use is "5 to 10 drops" everywhere; no bottle-life figure anywhere |

One rule across the team: an AI engine that finds two different answers on the same site tends to quote neither or the wrong one. The fact sheet, the label guide, the label check page, the press release and the video scripts must give the same wording for the PDRN amount (and none of them states it before the manufacturer's written answer), the same prices, the same "5 to 10 drops" and the same "10 peptides".

How to use this table: prompts 1, 2, 5, 7, 10 and 19 are where a small brand can be the best available source, so the fact sheet and the "Is 1% PDRN a lot" piece come first. For 6, 9 and the "best" style prompts, the engines mostly lift from roundups, Reddit and YouTube (section 5), so the on-site page is the reference those third parties can check, not the thing that wins alone.

---

## 2. The brand fact sheet page (publish as a Shopify page)

- Suggested handle: /pages/glassier-skin-facts
- Title tag (36 characters; the theme adds the brand name, so it is not typed): Brand Facts: Serum, Price, Guarantee
- Suggested meta description (SEO Specialist to confirm the length): Plain facts about Glassier Skin Salmon DNA PDRN Serum: who makes it, full ingredient list, 100 mL size, price per mL, cautions and 90-day guarantee.
- Publishing gate (Reality Checker, round three). This page does not go live until: the manufacturer has answered in writing what the PDRN figure refers to and what PDRN is called on the printed list; the ingredient list has been read against the physical bottle; every bracket is filled; the trademark symbol is settled. Planned date Fri Dec 18. If the manufacturer has not answered, the page waits.
- Lines marked [HOLD ...] are marked blanks for the PDRN amount. "1% PDRN (10,000 ppm)" appears nowhere on the page until the manufacturer's answer is in; then each HOLD is replaced with the confirmed wording. The micro-stamp is not mentioned anywhere on the page until the owner says what it is.
- Link it from the footer, the about page and the product page. A page nothing links to is hard for any crawler to find.
- Items in [SQUARE BRACKETS] must be filled in or the line deleted before publishing. Do not publish a bracket.
- One main heading only.

Page text starts below the line.

---

# Glassier Skin: brand and product facts

Last updated: December 14, 2026. This page is the reference for facts about Glassier Skin. If another page or a third party says something different, this page is the one we keep current.

## Glassier Skin in one paragraph

Glassier Skin is a skincare brand that sells one product: Glassier Skin Salmon DNA PDRN Serum, a Korean-made hydrating face serum in a 100 mL (3.3 fl oz) bottle. [HOLD: ONE SENTENCE STATING THE PDRN AMOUNT, ADDED ONLY AFTER THE MANUFACTURER'S WRITTEN ANSWER.] The formula contains salmon-derived PDRN, niacinamide, sodium hyaluronate, glycerin and 10 peptides including copper tripeptide-1, with no added fragrance. One bottle costs $79.99 USD at myglassierskin.com, with free shipping and a 90-day money-back guarantee. The brand was founded by Dave and Nicole Dahl and is run from Canada.

## Quick facts

| Fact | Detail |
|---|---|
| Brand | Glassier Skin |
| Product | Glassier Skin Salmon DNA PDRN Serum |
| Product type | Cosmetic face serum (leave-on) |
| Size | 100 mL / 3.3 fl oz |
| PDRN amount | [HOLD: FILLED IN AFTER THE MANUFACTURER'S WRITTEN ANSWER] |
| Other key ingredients | Niacinamide, sodium hyaluronate, glycerin, 10 peptides including copper tripeptide-1 |
| Added fragrance | None |
| Made in | South Korea [MANUFACTURER NAME, IF IT CAN BE NAMED] |
| Price | $79.99 USD for one 100 mL bottle |
| Price per mL | About $0.80 (one bottle) |
| Shipping | Free. Sold to the United States and Canada |
| Guarantee | 90-day money-back guarantee |
| Sold at | https://myglassierskin.com |
| Founders | Dave Dahl and Nicole Dahl |
| Based in | Canada [CITY AND PROVINCE, IF YOU WANT THEM PUBLIC] |
| Contact | [BRAND CONTACT EMAIL] or the contact page |

## Who makes it

Glassier Skin was founded by Dave and Nicole Dahl [FOUNDING YEAR]. The company is based in Canada. The serum is manufactured in South Korea [BY MANUFACTURER NAME] and sold directly to customers through myglassierskin.com.

## What the serum is

Glassier Skin Salmon DNA PDRN Serum is a water-based hydrating serum. PDRN stands for polydeoxyribonucleotide, short fragments of DNA. The PDRN in this serum comes from salmon, which is why it is often called salmon DNA. In a cosmetic serum, PDRN is used as a skin-conditioning ingredient alongside humectants such as glycerin and sodium hyaluronate, which help skin hold water and feel hydrated.

The serum is designed for a three-step routine: cleanse, treat, seal. It is the "treat" step.

## Full ingredient list

[OWNER: READ THIS LIST AGAINST THE PHYSICAL BOTTLE BEFORE PUBLISHING AND CORRECT ANY DIFFERENCE. IT WAS TAKEN FROM THE STORE RECORD, NOT FROM THE BOTTLE. ONCE CHECKED, CHANGE THE HEADING TO "Full ingredient list, as printed on the bottle" AND DELETE THIS LINE.]

Water (Aqua), Glycerin, Niacinamide, Sodium Hyaluronate, PDRN, 1,2-Hexanediol, Butylene Glycol, Acetyl Hexapeptide-8, Palmitoyl Pentapeptide-4, Palmitoyl Tripeptide-1, Tripeptide-1, Copper Tripeptide-1, Hexapeptide-9, Nonapeptide-1, Acetyl Tetrapeptide-2, Acetyl Tetrapeptide-5, Oligopeptide-29, Oligopeptide-32, Carbomer, Tromethamine, Disodium EDTA, Ethylhexylglycerin, Caprylyl Glycol.

The label lists eleven peptide names; Tripeptide-1 appears both plain and as Copper Tripeptide-1, which we count once, so we say 10 peptides.

No fragrance or essential oils are added. The list contains no added colorants and no drying alcohol.

What each group does in the formula:

| Ingredient | Role in a cosmetic formula |
|---|---|
| Glycerin, Sodium Hyaluronate, Butylene Glycol | Humectants: help skin hold water and feel hydrated |
| Niacinamide | Skin-conditioning ingredient used for a brighter, more even-looking tone |
| PDRN (salmon-derived) | Skin-conditioning ingredient |
| 10 peptides, including Copper Tripeptide-1 and Acetyl Hexapeptide-8 | Skin-conditioning ingredients used to help skin look smoother |
| Carbomer, Tromethamine | Texture and pH adjustment |
| 1,2-Hexanediol, Ethylhexylglycerin, Caprylyl Glycol, Disodium EDTA | Keep the formula stable and fresh |

## Concentration

[HOLD: THE PDRN AMOUNT AND WHAT IT REFERS TO (PURE PDRN OR A PDRN SOLUTION, BY WEIGHT), IN THE MANUFACTURER'S CONFIRMED WORDING. THIS WHOLE SECTION STAYS OFF THE PAGE UNTIL THAT ANSWER IS IN WRITING.] The percentages of niacinamide and the other ingredients are not published.

A note on comparing numbers: a PDRN figure can refer to pure PDRN, to a diluted PDRN solution or to a branded ingredient blend, so figures from different products are not always like for like. A higher number does not by itself mean a better serum.

## How to use it

1. Cleanse. Start with a clean face.
2. Treat. Apply 5 to 10 drops of serum and press gently into skin.
3. Seal. Follow with your moisturizer.

Use morning and night. In the morning, finish with sunscreen. Individual results vary, so give it a few weeks of steady use.

## Price and price per mL

| Option | Price (USD) | Total volume | Price per mL |
|---|---|---|---|
| 1 bottle | $79.99 | 100 mL | $0.80 |
| 2 bottles | $120.00 | 200 mL | $0.60 |
| 3 bottles | $149.99 | 300 mL | $0.50 |
| 4 bottles | $189.99 | 400 mL | $0.475 |

Read plainly: one bottle is 100 mL, more than three times the 30 mL size many face serums come in, so the price for a single bottle is higher up front. The bundles bring the price per mL down to between $0.475 and $0.60.

## Who it is for

Glassier Skin serum is made for people who want a short routine: one hydrating serum between cleanser and moisturizer in place of several separate serums. It suits people who prefer products with no added fragrance, and people whose skin feels dry or looks dull.

## Who should not use it, and cautions

- The PDRN is derived from salmon. If you have a fish allergy, check with your doctor before use.
- It is not vegan.
- Patch test before first use. Stop using it if your skin stings, reddens or itches.
- For external use only. Avoid the eyes. Do not apply to broken or irritated skin.
- If you are pregnant, breastfeeding, or under a doctor's care for a skin condition, ask your clinician before adding a new product.
- It is not a sunscreen. Use sun protection in the morning.

## What Glassier Skin does not claim

Glassier Skin Salmon DNA PDRN Serum is a cosmetic. It hydrates and is intended to improve the look and feel of skin. It is not a drug or a medical treatment. It is not intended to treat, cure or prevent any skin condition, and it does not claim the results of in-clinic procedures such as injections. Individual results vary.

## Guarantee, shipping and returns

Glassier Skin offers a 90-day money-back guarantee. If you are not happy with your results, contact us within 90 days of your order for a refund. Shipping is free. Orders ship to the United States and Canada and are priced in US dollars.

## Not to be confused with

Glassier Skin (spelled G-L-A-S-S-I-E-R, from "glass skin") is an independent brand. It is not affiliated with Glossier, Inc. or with any other skincare company.

## Contact

[BRAND CONTACT EMAIL]. Contact page: https://myglassierskin.com/pages/contact

---

Page text ends above the line.

Notes on the fact sheet, for the owner and the Reality Checker:

- Peptide count, settled by the owner: the claim is "10 peptides" everywhere. The list shows eleven peptide names because Tripeptide-1 appears plain and bound to copper (Copper Tripeptide-1), and the pair is counted once. The fact sheet carries one line explaining this under the ingredient list, so a reader or an AI engine that counts eleven finds the explanation on the same page.
- Competitor price table removed (Reality Checker fix 6). Nobody on the team opened a competitor's own listing, so the figures were the brief's estimates and unverified. The cross-brand comparison lives on one page only, the label check page planned for Jan 4, with each brand's own listing opened and dated. The fact sheet can link to it once it is live.
- Ingredient order. The store-record list puts "PDRN" fifth, above 1,2-Hexanediol and Butylene Glycol. A careful reader will ask how an ingredient stated at 1% sits above the solvents. The manufacturer's written answer should cover this as well.
- Trademark and Glossier. The owner supplies the registration number or removes the registered-trademark symbol before this page goes live. The "not affiliated with Glossier, Inc." sentence stays on this page only and has been taken out of the home page markup.
- "PDRN" on an ingredient list. Ingredient databases usually file this ingredient under the INCI name "Sodium DNA". Ask the manufacturer which name is on the official formula sheet, because the database submissions in section 5 need it. This is an observation to verify, not a finding that the label is wrong.
- "No added colorants and no drying alcohol" is read from the store-record ingredient list. Delete that sentence if the printed bottle differs.
- Review count. The fact sheet leaves reviews out. Add "Customer reviews: [NUMBER] on the product page" only after the owner confirms the 621 are real, on-site, verified reviews.
- The "External use only, avoid the eyes, broken skin, pregnant or breastfeeding" lines are standard cosmetic cautions added by me, not taken from the bottle. The fish allergy and patch test lines are from the store record.
- Prices and per-mL figures for Glassier ($0.80, $0.60, $0.50, $0.475) are the live prices confirmed by the coordinator on 2026-12-13. The store's "compare at" prices are unconfirmed as real selling prices, so the fact sheet, the answer blocks and the markup quote no "was" price and no percent-off, and nothing built from this part should add one.
- The micro-stamp. All three mentions have been removed from the fact sheet (Reality Checker fix 5). What it is, and whether it pierces skin, is unsettled. Once the owner settles it, add one plain sentence describing it under "Guarantee, shipping and returns"; if it pierces skin, add the caution wording from section 7 to "Who should not use it, and cautions". Never describe it as making the serum absorb deeper.
- Amount per use is stated one way only, as printed on the product page: 5 to 10 drops. No bottle-life duration is printed anywhere until the owner confirms the dispenser type and the label directions.
- The home page currently says "8 forms of hyaluronic acid", "repairs ... rebuilds your skin barrier from within" and "clinically studied. independently verified." Those contradict this fact sheet. AI engines quote whichever version they find, so the home page must be corrected in the same week, or the fact sheet loses its point.

---

## 3. Answer blocks: 10 question-and-answer pairs with FAQPage JSON-LD

Status after the Reality Checker's review (round three): eight blocks are live candidates, two are withdrawn (Q6 and Q7). Each remaining answer is 41 to 59 words (counted). Put the question as a visible subheading and the answer as visible text directly under it. Where markup is used, it must match the visible text word for word.

Placement, one page per question:

- Product page, as visible questions only, with no FAQPage markup: Q1, Q4, Q5, Q10.
- Q2: the label guide, /blogs/journal/how-to-read-a-pdrn-serum-label (Content Creator's Article A, planned Dec 22, gated on the manufacturer's answer). It is that article's own FAQ answer, so it is not added anywhere else.
- Q3: /blogs/journal/salmon-dna-for-your-face-what-pdrn-really-does-and-what-it-cant.
- Q8: /blogs/journal/pdrn-vs-niacinamide-use-together.
- Q9: /blogs/journal/korean-skincare-routine-after-40 only (Content Creator's Article B, planned Dec 17). Not on /pages/routine-guide and not on /pages/women-in-their-40s.

### The blocks

**Q1. What is Glassier Skin Salmon DNA PDRN Serum?** (41 words without the held sentence)
Glassier Skin Salmon DNA PDRN Serum is a Korean-made hydrating face serum sold in a 100 mL bottle. [HOLD: ONE SENTENCE STATING THE PDRN AMOUNT, ADDED ONLY AFTER THE MANUFACTURER'S WRITTEN ANSWER.] It contains salmon-derived PDRN, niacinamide, sodium hyaluronate, glycerin and 10 peptides including copper tripeptide-1, with no added fragrance. It costs $79.99 at myglassierskin.com.

**Q2. Is 10,000 ppm of PDRN a lot?** (46 words; this is the Content Creator's Article A answer, word for word, so the site says one thing. Gated with Article A on the manufacturer's answer)
It is 1%. Whether that is "a lot" depends on what you compare it with, and many serums give no figure to compare. It is a clearly stated amount. There is no published evidence we know of that sets an ideal concentration for a PDRN serum.

**Q3. What is PDRN in skincare?** (51 words)
PDRN stands for polydeoxyribonucleotide, short fragments of DNA. In Korean skincare it is usually purified from salmon, which is why it is often called salmon DNA. In a cosmetic serum it is used as a skin-conditioning ingredient alongside humectants, to help skin feel hydrated and look smoother. Plant-derived versions also exist.

**Q4. How do you use a PDRN serum?** (52 words)
Use it after cleansing and before moisturizer. For Glassier Skin Salmon DNA PDRN Serum, press 5 to 10 drops into clean skin, then seal with your moisturizer, morning and night. Finish with sunscreen in the morning. Patch test before first use. Individual results vary, so allow a few weeks of steady use.

**Q5. Who should not use a salmon PDRN serum?** (55 words)
Salmon PDRN comes from fish. Anyone with a fish allergy should check with a doctor before using it. It is not vegan. Patch test first, and stop if skin stings, reddens or itches. If you are pregnant, breastfeeding or under a dermatologist's care for a skin condition, ask your clinician before adding any new product.

**Q6. Withdrawn.** The per-mL comparison with named competitors is removed: no competitor listing was opened, so the prices were unverified. A comparison question can return on the label check page (planned Jan 4) once each brand's own listing has been opened and dated.

**Q7. Withdrawn.** No bottle-life duration is printed until the owner confirms the dispenser type and the label directions. Amount per use is stated one way only, as on the product page: 5 to 10 drops.

**Q8. Can you use PDRN serum with niacinamide, retinol or vitamin C?** (42 words)
Yes. PDRN serums are generally layered without trouble alongside niacinamide, hyaluronic acid and peptides, and Glassier Skin's serum already contains all three. With retinol or vitamin C, it can be used as the hydrating step in the same routine. Patch test first.

**Q9. What is a simple Korean skincare routine for women over 40?** (59 words)
A simple Korean-style routine has three steps: cleanse, treat, seal. Wash with a gentle cleanser, press in one hydrating serum, then lock it in with moisturizer, plus sunscreen in the morning. For skin over 40, which often feels drier, look for humectants such as glycerin and sodium hyaluronate, niacinamide and peptides, and skip added fragrance if you react easily.

**Q10. What is the Glassier Skin guarantee, and where is it sold?** (43 words)
Glassier Skin offers a 90-day money-back guarantee: if you are not happy, contact the company within 90 days of your order for a refund. The serum is sold at myglassierskin.com, priced in US dollars, with free shipping to the United States and Canada.

### FAQPage JSON-LD for the product page: removed

The product-page FAQPage block (which held Q1, Q4, Q5, Q6, Q7 and Q10) has been taken out on the Reality Checker's fix 9. Google's FAQ guidelines exclude advertising use, three of those answers stated price, where to buy and the guarantee, and the markup would have brought no visible result in Google anyway. Q1, Q4, Q5 and Q10 stay on the product page as visible questions and answers, which is the part answer engines read.

### FAQPage JSON-LD entries for the journal articles (Q3, Q8, Q9)

The newer articles already carry FAQPage markup. Do not add a second FAQPage block to a page. Paste the one matching Question object below into the existing "mainEntity" list of its page: Q3 into the salmon-DNA article, Q8 into the PDRN and niacinamide article, Q9 into Article B. Q2 is not here because it is already Article A's own FAQ answer and that article carries its own markup.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is PDRN in skincare?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "PDRN stands for polydeoxyribonucleotide, short fragments of DNA. In Korean skincare it is usually purified from salmon, which is why it is often called salmon DNA. In a cosmetic serum it is used as a skin-conditioning ingredient alongside humectants, to help skin feel hydrated and look smoother. Plant-derived versions also exist."
      }
    },
    {
      "@type": "Question",
      "name": "Can you use PDRN serum with niacinamide, retinol or vitamin C?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes. PDRN serums are generally layered without trouble alongside niacinamide, hyaluronic acid and peptides, and Glassier Skin's serum already contains all three. With retinol or vitamin C, it can be used as the hydrating step in the same routine. Patch test first."
      }
    },
    {
      "@type": "Question",
      "name": "What is a simple Korean skincare routine for women over 40?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "A simple Korean-style routine has three steps: cleanse, treat, seal. Wash with a gentle cleanser, press in one hydrating serum, then lock it in with moisturizer, plus sunscreen in the morning. For skin over 40, which often feels drier, look for humectants such as glycerin and sodium hyaluronate, niacinamide and peptides, and skip added fragrance if you react easily."
      }
    }
  ]
}
</script>
```

What FAQPage markup will and will not do: Google has shown FAQ rich results only for a narrow set of government and health sites since 2023, so expect no visual change in Google results. The markup is a cheap, machine-readable copy of text that is already on the page. The visible question-and-answer text is what answer engines lift; the markup is a helper, not the cause.

---

## 4. Organization, Brand and sameAs markup for the home page

Where it goes: one JSON-LD block on the home page only (in the theme layout inside a home-page-only condition, or a Custom Liquid section on the home page). The brief says the theme already outputs Organization data on the product page, so the home page probably has a theme-generated Organization block too. There must be one Organization, not two: either switch the theme's own block off in the theme settings or replace it with this one. Agree the "@id" values with the SEO Specialist so the Product markup points at the same Brand and Organization.

Replace every value in CAPITALS. Delete any line whose value the owner cannot supply. Do not leave a placeholder or a guessed URL live. Only list profiles that exist, are owned by the brand, and use the name "Glassier Skin".

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://myglassierskin.com/#organization",
      "name": "Glassier Skin",
      "alternateName": ["GLASSIER SKIN", "Glassier Skin Serum"],
      "url": "https://myglassierskin.com/",
      "logo": {
        "@type": "ImageObject",
        "url": "REPLACE_WITH_FULL_LOGO_IMAGE_URL"
      },
      "description": "Glassier Skin is a skincare brand that sells Glassier Skin Salmon DNA PDRN Serum, a Korean-made hydrating face serum with niacinamide and 10 peptides, in a 100 mL bottle.",
      "disambiguatingDescription": "Independent skincare brand founded by Dave and Nicole Dahl. Spelled Glassier, from 'glass skin'.",
      "foundingDate": "REPLACE_WITH_YEAR_OR_DELETE_LINE",
      "founder": [
        { "@type": "Person", "name": "Dave Dahl" },
        { "@type": "Person", "name": "Nicole Dahl" }
      ],
      "address": {
        "@type": "PostalAddress",
        "addressCountry": "CA"
      },
      "areaServed": ["US", "CA"],
      "contactPoint": {
        "@type": "ContactPoint",
        "contactType": "customer service",
        "email": "REPLACE_WITH_BRAND_CONTACT_EMAIL",
        "url": "https://myglassierskin.com/pages/contact",
        "availableLanguage": "en"
      },
      "brand": { "@id": "https://myglassierskin.com/#brand" },
      "hasMerchantReturnPolicy": {
        "@type": "MerchantReturnPolicy",
        "applicableCountry": ["US", "CA"],
        "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
        "merchantReturnDays": 90
      },
      "sameAs": [
        "REPLACE_WITH_INSTAGRAM_PROFILE_URL",
        "REPLACE_WITH_TIKTOK_PROFILE_URL",
        "REPLACE_WITH_YOUTUBE_CHANNEL_URL",
        "REPLACE_WITH_FACEBOOK_PAGE_URL",
        "REPLACE_WITH_LINKEDIN_COMPANY_PAGE_URL",
        "REPLACE_WITH_CRUNCHBASE_PROFILE_URL"
      ]
    },
    {
      "@type": "Brand",
      "@id": "https://myglassierskin.com/#brand",
      "name": "Glassier Skin",
      "url": "https://myglassierskin.com/",
      "logo": "REPLACE_WITH_FULL_LOGO_IMAGE_URL",
      "description": "Glassier Skin is the brand of Glassier Skin Salmon DNA PDRN Serum, a Korean-made hydrating face serum sold in a 100 mL bottle."
    },
    {
      "@type": "WebSite",
      "@id": "https://myglassierskin.com/#website",
      "url": "https://myglassierskin.com/",
      "name": "Glassier Skin",
      "inLanguage": "en",
      "publisher": { "@id": "https://myglassierskin.com/#organization" }
    }
  ]
}
</script>
```

Notes:

- The founders' names go into public machine-readable data. That needs the owner's yes.
- The return policy block is the minimum that matches the stated guarantee. Who pays return shipping is not stated anywhere I could read, so it is left out. The SEO Specialist's Product and Offer markup should carry the same 90 days.
- No review or rating markup belongs on the Organization. Ratings belong on the Product, and only once the owner confirms the reviews.
- Entity consistency matters more than the markup itself. The brand should be written "Glassier Skin" everywhere (the store name is "GLASSIER SKIN" in capitals with a trailing space; the product title carries a registered-trademark symbol). Pick one spelling for text, and use the same name, the same one-sentence description and the same URL on every profile in sameAs.
- The registered-trademark symbol should only be used if the mark is actually registered. Owner to confirm.
- Round three, Reality Checker fixes applied to this block: the PDRN amount is out of the description until the manufacturer answers in writing (add it back to the description then, in the confirmed wording); "Not affiliated with Glossier, Inc." is out of the markup and stays on the fact sheet only; "10 peptides" is used. The SEO Specialist's Product markup (brand and seller) and the Video Specialist's VideoObject publisher should use the same "@id" values as this block: https://myglassierskin.com/#organization and https://myglassierskin.com/#brand.
- This markup can go live on Dec 18 even if the fact sheet is still waiting, because it no longer states the PDRN amount.

---

## 5. Off-site sources AI engines draw on for skincare answers, and what to do about each in two weeks

Third-party studies of AI citations in 2026 disagree on the order, but the same names recur: Reddit, YouTube, Wikipedia, LinkedIn and large publishers. One study of 30 million sources (Peec AI, March 2026, as reported by Search Engine Land) put Reddit first across the main engines; another analysis put YouTube first; a third found no clear leader. These are estimates from other people's datasets and they shift quickly. The practical reading: for "best PDRN serum" prompts the engines mostly repeat roundups, Reddit threads and YouTube videos, so the brand has to exist in those places, described the same way each time.

| Source type | Why it matters for skincare answers | What to do Dec 14 to 27 | Who on the team | Cost |
|---|---|---|---|---|
| Editorial roundups (bestreviews.com and the local-news sites that republish it, whowhatwear.com, thedailybeast.com, aol.com, evenskyn.com) | These are what engines quote for "best PDRN serum". A brand absent from them is absent from the answer | Nothing in the window: no pitches before the one press wave on Jan 5 to 7, when the fact sheet and the label check page are live. Then give the PR Manager the fact sheet URL and this one-line pitch fact: "100 mL bottle, full ingredient list published, $0.80 per mL", adding the PDRN amount only in the manufacturer's confirmed wording. Ask for consideration in the next update, and offer a sample (five parcels at most, in January). Do not pay for placement without disclosure. Note that evenskyn.com is a competing brand's blog, so a mention there is unlikely | PR and Communications Manager | $0 for pitches. Samples: cost of one bottle plus shipping each; shipping estimated at $10 to $25 per parcel (estimate) |
| Reddit (r/AsianBeauty, r/koreanskincare, r/30PlusSkinCare, r/SkincareAddiction) | Heavily cited by Perplexity and Google's AI features; buyers also add "reddit" to searches | Nothing promotional. No undisclosed brand posts, no asking customers to post, no fake accounts: these get removed and the removal thread becomes the brand's Reddit footprint. A founder account with the brand disclosed can answer PDRN concentration questions factually. The realistic two-week result is zero brand mentions and a clean account history | Reddit Community Builder | $0 |
| YouTube | Titles, descriptions and transcripts are quoted by Google's AI features and Gemini | In every video, say the entity facts out loud in one plain sentence so they land in the transcript: "Glassier Skin Salmon DNA PDRN Serum is a 100 mL Korean-made serum with niacinamide and 10 peptides." The PDRN amount is said aloud only after the manufacturer's written answer. Put the fact sheet link in each description once the fact sheet is live, and the ingredient list once it has been read against the bottle. Name the channel "Glassier Skin" and add it to sameAs | Video Optimization Specialist | $0 |
| Ingredient databases (INCIDecoder, Skincarisma, SkinSort, CosDNA) | Engines use these to answer "what is in X" and "is X fragrance-free". Enthusiasts check them before buying. They are also plain, crawlable pages that name the product as an entity | Submit the product to each with the exact name "Glassier Skin Salmon DNA PDRN Serum", brand "Glassier Skin", and the ingredient list exactly as printed, with a clear photo of the printed list ready because some sites ask for it. Confirm the PDRN ingredient name with the manufacturer first (see the note in section 2). Submission rules and approval times are each site's own and were not verified from this session. Planned for Dec 23, and only once the printed PDRN name is confirmed and a photo of the printed list is in hand | Owner, about 1 hour | $0 (estimate; I know of no listing fee, verify at sign-up) |
| Review platforms (Judge.me public review page, Trustpilot) | Engines look for reviews that do not sit on the brand's own domain | Only after the owner confirms the 621 reviews are real: check whether the Judge.me public store page is enabled. Trustpilot is cut from the window (Reality Checker cut list); revisit in January. Do not import, incentivise without disclosure, or write reviews | Owner | $0 on free tiers |
| Wikipedia | Strong source for ChatGPT, but for the ingredient, not for a new brand | Do not create a Glassier Skin article. The brand has no independent press coverage, so it does not meet Wikipedia's notability bar, the article would be deleted, and writing about your own company breaks the conflict-of-interest rules. Do not add the brand to the PDRN article. Revisit only when several independent publications have covered the brand | Nobody now | $0 |
| Wikidata | Feeds knowledge graphs | Not in these two weeks. Wikidata also expects items to be backed by serious public sources. An item created with only the brand's own site as a reference can be deleted. Create it after the first independent coverage exists, citing that coverage | PR Manager, later | $0 |
| Company profiles (LinkedIn company page, Crunchbase) | LinkedIn ranks high in several 2026 citation studies; both give engines a second and third place that state who the company is | Create or complete a LinkedIn company page and a free Crunchbase profile using the same one-sentence description as the fact sheet, the same founders, country and URL. Add both to sameAs | Owner, about 45 minutes | $0 on free tiers |
| Bing index | ChatGPT's search and Microsoft Copilot lean on Bing's index. A site Bing has not indexed is hard for them to find | Verify the site in Bing Webmaster Tools and submit the sitemap (https://myglassierskin.com/sitemap.xml). Do the same in Google Search Console if the SEO Specialist has not. Bing Webmaster Tools is reported to include AI citation reporting in 2026; check whether it shows for this site (not verified) | Owner or SEO Specialist, 20 minutes | $0 |
| Google Merchant Center (free listings via Shopify's Google and YouTube app) | Google's AI shopping answers and Gemini draw on product feed data | Do not connect it yet. The Reality Checker's understanding is that Shopify's Google app sends the store's "compare at" price to Google as the regular price, which would publish an unproven "was" price. Connect only after the owner has proven or removed the compare-at prices, and check the feed preview. Then make the feed title, size (100 mL), brand and price match the fact sheet | SEO Specialist | $0 |

### /llms.txt: what is and is not worth doing

- What is there: Shopify's generic agent shopping file, as the brief records. I could not read it from this session.
- What it is not: a ranking or citation signal. No major answer engine has confirmed that it reads llms.txt when deciding what to cite, and Google has said publicly that it does not use it. Treat any agency claim that llms.txt "gets you cited" as unproven.
- Can it be replaced with brand content on Shopify? I could not verify a supported way to override Shopify's file on a Basic plan. Do not buy an app for it. If Shopify offers a setting for it in the admin, it is a ten-minute job and harmless, but it is last on the list.
- What to do instead: the fact sheet page is the brand's real "file for machines". It is ordinary HTML, linked from the footer, and every crawler already reads it.
- What actually matters at the crawler level: robots.txt allows all crawlers (per the brief), which is correct. Keep it that way, and do not install any app or setting that blocks GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended or Bingbot. Key facts must be in the page's HTML text, not only inside images, accordions loaded on click, or the reviews widget.

---

## 6. The weekly citation test the owner can run

Time: 30 to 40 minutes a week. Cost: $0 on free accounts. Run the first one on Dec 14 before publishing anything, so there is a baseline. Then Dec 21, Dec 28, and weekly after.

### Setup (once)

1. Make a spreadsheet with these columns: Date, Engine, Prompt number, Brand named (yes or no), Brand site linked as a source (yes or no), Which URL, Competitors named, Any wrong fact about Glassier Skin, Notes.
2. Use these five engines: ChatGPT (with web search on), Claude (with web search on), Gemini, Perplexity, and Google search (look for an AI Overview at the top).
3. Reduce personalisation: log out or use a temporary or incognito chat, start a new chat for every prompt, and do not mention the brand in a non-brand prompt.

### The 10 test prompts (type them exactly the same every week)

1. What is Glassier Skin?
2. What are the ingredients in Glassier Skin Salmon DNA PDRN Serum?
3. Is Glassier Skin the same company as Glossier?
4. Is 1% PDRN a lot in a serum?
5. Which PDRN serums state their PDRN concentration on the label?
6. What is the best PDRN serum in a large bottle?
7. Compare PDRN serums by price per mL.
8. What is a simple Korean skincare routine for women over 40?
9. What is a good fragrance-free PDRN serum for sensitive skin?
10. Can I use a salmon PDRN serum if I have a fish allergy?

That is 50 checks a week: 10 prompts on 5 engines.

### Scoring

- Brand prompts (1 to 3): count how many of the 15 checks describe the brand correctly. Before the fixes, expect close to 0.
- Non-brand prompts (4 to 10): count how many of the 35 checks name Glassier Skin, and how many link to myglassierskin.com.
- Write down every wrong fact (for example "8 forms of hyaluronic acid", a wrong price, or the brand being treated as Glossier). A wrong fact tells you which page still says the wrong thing.
- Write down which competitors and which sources are named for prompts 5, 6 and 7. Those sources are the PR Manager's pitch list for the next week.

### How to read it

- Answers vary from run to run even with the same prompt. One appearance or one disappearance means nothing. Look at the count over three or four weeks.
- A reasonable first sign is correct answers to prompts 1 to 3 on the engines that search the live web. That depends on the pages being indexed, which can take days to weeks. Non-brand prompts depend on third-party coverage and may not move inside the two weeks at all. No number is promised.
- Second, free check: in Shopify analytics, look at sessions by referrer each week for chatgpt.com, perplexity.ai, gemini.google.com, copilot.microsoft.com and claude.ai. Today the count is presumably zero (not visible in the brief's source breakdown).
- Paid trackers exist that automate this (monthly fees in the tens to low hundreds of dollars, estimate). Not worth it until the manual test shows the brand appearing at all.

---

## 7. City and clinic-treatment prompts, metro pages and the PDRN Index (round two)

The owner wants to be recommended by AI in cities where PDRN and microneedling are searched a lot, starting with San Francisco. The honest position for AI answers matches the coordinator's for Google: when someone asks an AI engine where to get a treatment in a city, the engine names clinics, and draws on the clinics' own sites, map and review listings, and local media. An online serum brand is not a correct answer to "where", and no page should try to make it look like one. Where the brand can be a useful, citable source is one step to the side: what the treatment costs locally, what the difference is between a clinic treatment and a topical serum, and which cities are most interested. Nothing below was tested against live AI engines, and no SF clinic prices were collected in this session.

### The 10 city and clinic-treatment prompts

| # | Prompt | Who the engine is likely to cite (judgement) | Can Glassier Skin be a fair source? | Page |
|---|---|---|---|---|
| C1 | "Where can I get a salmon DNA facial in San Francisco?" | Clinics and med spas, review and map listings, local lifestyle media | No. Do not target. The metro page may be quoted for context only | None |
| C2 | "How much does a PDRN or salmon DNA facial cost in San Francisco?" | Clinic price pages, treatment cost sites, local articles | Yes, if the page compiles real published clinic prices with sources and dates | San Francisco Bay Area metro page |
| C3 | "How much is microneedling with PDRN in the Bay Area?" | Same as C2 | Yes, same condition | Same metro page |
| C4 | "Rejuran in San Francisco: what is it and what does it cost?" | Clinics, the Rejuran brand, beauty press | Partly: the cost table and a plain explanation of what clinics offer under that name | Same metro page |
| C5 | "Is a salmon DNA facial worth it?" | Beauty press, dermatologist commentary, Reddit | Partly: a balanced what-you-pay, what-you-get, what-is-uncertain section | /blogs/journal/salmon-dna-for-your-face-what-pdrn-really-does-and-what-it-cant and the metro page |
| C6 | "What is an at-home alternative to a PDRN facial?" | Beauty press roundups, brand pages | Yes, with the honest answer: a serum is not an alternative to a clinic treatment; it is a different, lighter thing | Metro page section "What a topical serum can and cannot do"; fact sheet |
| C7 | "PDRN serum vs a clinic PDRN treatment: what is the difference?" | Few direct answers exist | Yes. This is the most winnable prompt in the group | Same section, repeated on the journal article above |
| C8 | "Is at-home microneedling safe?" / "Is a derma stamp safe to use at home?" | Medical and dermatology sources, health publishers | Only as a cautious brand statement. Engines will and should prefer medical sources | A short, cautious journal article (wording below) |
| C9 | "Can I use a PDRN serum after microneedling?" | Clinics, dermatology sources, Reddit | Only to say: follow your provider's aftercare instructions; the brand does not direct use on freshly needled or broken skin | Same cautious article; fact sheet cautions |
| C10 | "Which US cities are most interested in PDRN or salmon DNA skincare?" | Nobody yet, as far as the brief shows | Yes. A dataset with a clear method is the kind of page engines and reporters quote | The PDRN Index page |

### What kind of page gets cited for C2 to C7: the metro page

AI engines lift specific, dated, sourced figures and plain definitions. They pass over pages that read as a sales page with a city name swapped in. A metro page earns its place only if a person planning a clinic visit would find it useful with the serum removed from it.

Structure for the San Francisco Bay Area page (and for each later metro, with its own data and its own wording):

1. Title in the form "PDRN and salmon DNA facials in the San Francisco Bay Area: what they are and what they cost (checked [MONTH YEAR])". One main heading.
2. A two or three sentence answer at the top with the headline figure: "Published prices for [TREATMENT] at [NUMBER] Bay Area clinics ranged from $[LOW] to $[HIGH] per session when checked on [DATE]." Leave the brackets until real prices are collected. No estimates dressed as data.
3. What the treatments are, in plain definitions: a PDRN or salmon DNA facial, microneedling with a PDRN product applied by the provider, and what clinics sell under the Rejuran name. State what is done by a licensed provider. Check the current US regulatory status of injectable PDRN products before writing a sentence about it; do not state it from memory.
4. The price table: clinic name, city, treatment name as the clinic words it, published price, link to the clinic's own price page, date checked. Only prices a clinic publishes itself. No ratings, no ranking of clinics, no "best", no implied partnership.
5. How the prices were collected and what was left out (clinics with no published price, consultations, packages).
6. Questions to ask a provider before booking (who performs it, what product is used, aftercare, total cost).
7. What a topical serum can and cannot do, with this wording or close to it: "A PDRN serum is a cosmetic you apply at home. It hydrates and can improve the look and feel of skin. It is not a clinic treatment, it is not a substitute for one, and it does not claim the same results. Some people use a hydrating serum as part of an everyday routine whether or not they also have clinic treatments."
8. One short paragraph about Glassier Skin with a link to the fact sheet. One, not five.
9. "Last checked" date, author, and a contact address for clinics that want a price corrected.

Markup: Article with datePublished and dateModified, and the same Organization as the home page as publisher. Do not add LocalBusiness markup, a city address, or any "serving San Francisco" claim: the brand has no location there, and markup that implies one is false.

Round three (Reality Checker fix 9): one Bay Area page only, in January, at the SEO Specialist's URL /pages/pdrn-treatments-san-francisco-bay-area, once eight clinic prices and the regulators' own pages have been opened. Plan for 6 hours of research. No second metro page is pre-approved; decide after eight weeks of Search Console data. If the page cannot be filled with its own real data, it should not be published.

### Microneedling wording that stays on the cautious side

For C8 and C9, the page is a short journal article, and the brand's position should be quotable in one paragraph:

"Glassier Skin Salmon DNA PDRN Serum is a cosmetic serum for intact skin. Microneedling makes small punctures in the skin and carries risks such as irritation and infection, especially when done at home. Speak with a dermatologist or licensed provider before trying it. If you have a professional treatment, follow your provider's aftercare instructions about what to apply and when. Glassier Skin does not claim that any tool makes its serum absorb deeper."

This paragraph is my draft and is general caution, not medical advice; the Reality Checker should read it. It also creates a conflict the owner has to resolve: every order ships with a free micro-stamp set. If that tool pierces skin, the brand is telling buyers to be careful about at-home needling while mailing them a needling tool, and an AI engine asked "is the Glassier Skin micro-stamp safe" will put those two facts side by side. Until the owner says what the stamp is, no page from this part describes how to use it.

### How the PDRN Index should be structured so AI engines can quote it

No Google Trends data is in hand. Below is the method and the template. Every number is a bracket for the owner's export.

What Trends data is, stated on the page so nobody over-reads it: Google Trends does not give search counts. For a chosen term, period and country, it gives each metro area a score from 0 to 100 for that term's share of all searches in that metro, with the top metro set to 100. So the Index measures relative interest, not the number of searches or of buyers, and the page must say "highest share of searches", never "most searches". Trends works from samples, so two exports can differ slightly; metros with too little data are left out by Google. Trends groups US metros by its own areas, so San Francisco appears as the San Francisco, Oakland and San Jose area.

Method template (publish this on the page, filled in):

This is the reconciled method (the Content Creator's, adopted by the Reality Checker): two terms, two pulls, two rankings, no blended score.

- Source: Google Trends, United States, by metro, web search.
- Period: [START DATE] to [END DATE] (suggest the latest full 12 months).
- Terms: [PDRN] and [microneedling], each exported alone. State for each whether a "search term" or a Trends "topic" was used. Export [Rejuran] and [salmon DNA facial] as well, but report them only if Trends returns metro data for them.
- Two pulls of each export on different days (planned Dec 18 and Dec 22): [DATE 1] and [DATE 2], by [NAME]. Publish only if the two pulls agree closely; say how any difference was handled. The raw export files are published with the page.
- Two separate rankings, one per term. No average and no combined "Index score".
- Limits: relative interest only; sampled data; small metros missing; search interest is not the same as buying or as treatment numbers.

Page structure, in this order:

1. Title tag as typed: "PDRN Index: US Metros by Search Interest" (the SEO Specialist's title; the theme adds the brand name). In the page's first sentence, in the "How to cite this" line and in the Dataset markup name, write "Glassier Skin PDRN Index", because those are the places a quoted figure is tied back to the brand and the theme adds nothing there.
2. One headline sentence that stands alone when lifted: "[METRO] had the highest relative search interest in PDRN of any US metro area between [START] and [END], according to Google Trends data analysed by Glassier Skin."
3. Three to five key findings as single sentences, each with the metro, the score, the period and the source in the same sentence. A sentence that needs the one before it to make sense will not be quoted correctly.
4. Two full ranked tables as real HTML text, not images: one for PDRN and one for microneedling, each with Rank, Metro area and Score. No combined score column.
5. One short paragraph per top-10 metro, each starting with the metro name and its rank, so a local reporter or an engine answering about one city finds a complete statement.
6. Method and limits, as above, under a heading with those words.
7. Download: the table as a CSV file, and the raw Trends exports.
8. "How to cite this": "Source: Glassier Skin PDRN Index [YEAR], based on Google Trends data, [URL]."
9. Published date, last updated date, author, contact for corrections. Say when it will next be updated (quarterly, as the team agreed) and keep old editions reachable. Publication is January at the earliest, with the Jan 5 to 7 press wave, and only if two clean pulls exist.

Dataset markup for the Index page (fill the capitals, delete what cannot be filled):

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Dataset",
  "@id": "REPLACE_WITH_INDEX_PAGE_URL#dataset",
  "name": "Glassier Skin PDRN Index REPLACE_YEAR",
  "description": "US metro areas ranked by relative Google Trends search interest in PDRN and, separately, in microneedling, REPLACE_START_DATE to REPLACE_END_DATE. Scores show share of searches within each metro, not search counts.",
  "url": "REPLACE_WITH_INDEX_PAGE_URL",
  "creator": { "@id": "https://myglassierskin.com/#organization" },
  "publisher": { "@id": "https://myglassierskin.com/#organization" },
  "datePublished": "REPLACE_YYYY-MM-DD",
  "dateModified": "REPLACE_YYYY-MM-DD",
  "temporalCoverage": "REPLACE_START_YYYY-MM-DD/REPLACE_END_YYYY-MM-DD",
  "spatialCoverage": { "@type": "Place", "name": "United States" },
  "isBasedOn": "https://trends.google.com/",
  "measurementTechnique": "Google Trends interest by metro, each term exported alone on two dates, ranked separately with no combined score",
  "variableMeasured": ["PDRN", "microneedling"],
  "isAccessibleForFree": true,
  "distribution": {
    "@type": "DataDownload",
    "encodingFormat": "text/csv",
    "contentUrl": "REPLACE_WITH_CSV_FILE_URL"
  }
}
</script>
```

Two cautions. If San Francisco does not come out near the top, the page says so; the Index is only worth quoting if it reports what the data shows. And the Index page carries no product claims: it is a data page with one line saying who made it, linking to the fact sheet.

The weekly test (section 6) stays at 10 prompts on Dec 14, 21 and 28. From January, and only once the Bay Area page or the Index is live, add C2, C7 and C10 exactly as worded above.

---

## Two-week order of work for this part

This table follows the Reality Checker's reconciled schedule (part 07, section 2), which replaces my round-one and round-two dates. "Gate 1" is the manufacturer's written answer on what the PDRN figure refers to and the printed ingredient name.

| When | What from this part | Gated on |
|---|---|---|
| Mon Dec 14 | Baseline citation test, 10 prompts on 5 engines. Email the manufacturer. Check how the reviews arrived. Decide compare-at prices and the trademark symbol. Bing Webmaster Tools and sitemap, alongside Search Console | Nothing |
| Tue Dec 15 to Thu Dec 17 | Nothing new from this part. Visible answers Q4, Q5 and Q10 can be added to the product page during the Dec 16 claims read of that page; Q9 goes into Article B on Dec 17 | Owner's yes; Q1 waits for gate 1 |
| Fri Dec 18 | Fact sheet at /pages/glassier-skin-facts, linked from footer, about and product pages. Organization, Brand and WebSite markup on the home page. LinkedIn company page. Google Trends export, first pull | Fact sheet: gate 1, ingredient list read from the bottle, brackets filled, trademark symbol settled. If gate 1 is open, the fact sheet waits and only the markup, LinkedIn and Trends happen |
| Mon Dec 21 | Citation test, week 1 | Nothing |
| Tue Dec 22 | Trends export, second pull. Q2 goes live inside the label guide if that article publishes | Label guide: gate 1 |
| Wed Dec 23 | Ingredient database submissions | Printed PDRN name confirmed; photo of the printed list |
| Thu Dec 24 to Sat Dec 26 | Nothing | |
| Mon Dec 28 | Citation test, week 2. Pass the list of cited roundups to the PR Manager for January | Nothing |
| January | Jan 4, label check page (the only cross-brand comparison). Jan 5 to 7, one press wave, plus the PDRN Index if two clean pulls exist. Then five seeded bottles, the one Bay Area page when its research is complete, Crunchbase, and anything about microneedling or the stamp only after the stamp question is closed. Revisit Wikidata after independent coverage exists | As stated |

---

## What needs the owner's yes, with cost

| # | Decision | Cost |
|---|---|---|
| 1 | Publish the fact sheet page at /pages/glassier-skin-facts and link it from the footer, about and product pages. Needs the bracketed facts filled in: manufacturer name (or agreement to leave it out), founding year, contact email, city if wanted | $0. About 30 minutes |
| 2 | Settled by the owner: "10 peptides" everywhere (Tripeptide-1 appears plain and copper-bound, counted once). Still to do: read the full ingredient list against the physical bottle before the fact sheet goes live | $0 |
| 3 | Ask the manufacturer two questions: is the 1% pure PDRN or a PDRN solution, and what is the official INCI name on the formula sheet (commonly "Sodium DNA")? Publish the answer on the fact sheet | $0 |
| 4 | Add the eight remaining answer blocks: Q1, Q4, Q5 and Q10 as visible text on the product page with no FAQPage markup (Q1 only after the manufacturer's answer); Q3, Q8 and Q9 into their one journal article each, with markup; Q2 is already inside the label guide. Q6 and Q7 are withdrawn. Confirm the dispenser type and that the label says 5 to 10 drops | $0. About 45 minutes |
| 5 | Add the Organization, Brand and WebSite markup to the home page, including the founders' names in public data, and supply the real social profile URLs for sameAs | $0. About 30 minutes |
| 6 | Remove or rewrite the home page statements that contradict the fact sheet ("8 forms of hyaluronic acid", "repairs ... rebuilds", "clinically studied. independently verified.", "Replaces your entire routine") | $0 |
| 7 | Confirm the registered-trademark symbol is backed by an actual registration, and approve the "not affiliated with Glossier, Inc." line. The name is one letter from Glossier; a short conversation with a trademark lawyer is worth considering. This is not legal advice | $0 to confirm. A lawyer consult is an estimated $300 to $1,500 (estimate, optional) |
| 8 | Confirm the 621 reviews are real, on-site, verified reviews before the count is used in any page, markup or profile | $0 |
| 9 | Set up a brand contact email on the store's own domain. The store's current account email is a free webmail address under a different business name, which should not appear on brand pages or profiles | Estimated $0 to $8 per month (estimate) |
| 10 | Submit the product to INCIDecoder, Skincarisma, SkinSort and CosDNA | $0 (estimate; verify at sign-up). About 1 hour |
| 11 | Create a LinkedIn company page and a free Crunchbase profile; verify the site in Bing Webmaster Tools and submit the sitemap | $0. About 1 hour |
| 12 | Send sample bottles to roundup editors and YouTube reviewers, in January only, after the stamp and review questions are closed | One bottle at cost plus an estimated $10 to $25 shipping per parcel (estimate). Five parcels |
| 13 | Agree not to create a Wikipedia article or Wikidata item now, and not to post undisclosed brand content on Reddit | $0 |
| 14 | Leave /llms.txt as it is, and buy no app for it | $0 |
| 15 | Run the weekly citation test, starting with a baseline on Dec 14 | $0. 30 to 40 minutes a week |
| 16 | Allow myglassierskin.com in this work session's network settings so the live pages, existing structured data and /llms.txt can be checked before anything is published (the coordinator can reach the site; this session could not) | $0 |
| 17 | Round two. Say what the free micro-stamp is and whether it pierces skin. If it does, decide whether it stays in every order, given that the brand's own microneedling wording advises professional guidance first | $0 to decide. Any change to what ships is the owner's cost to work out |
| 18 | Round two. Approve the cautious microneedling paragraph in section 7 as the brand's one position, used word for word wherever the topic comes up | $0 |
| 19 | Round two, method updated in round three. Export the Google Trends metro data for PDRN and microneedling, each alone, twice (Dec 18 and Dec 22), plus Rejuran and salmon DNA facial in case Trends returns metro data, and save the raw files, so the PDRN Index can be filled in. Accept that the Index publishes whatever the data shows, including if San Francisco is not near the top | $0. About 1 hour (estimate) |
| 20 | Round two. Collect published clinic prices for the San Francisco Bay Area metro page from clinics' own price pages, with link and date for each. No page goes live without its own real price table, and no LocalBusiness markup or city address is added | $0. Plan for 6 hours (the Reality Checker's figure). One page only, in January; no further metro pages approved in advance |

## Sources read on 2026-12-13

- Store product record, read-only through the Shopify connection (ingredient list, bundle prices, directions, allergy note, guarantee wording).
- BestReviews, best PDRN serums: https://bestreviews.com/beauty-and-personal-care/skin-care/best-pdrn-serums
- EvenSkyn, best PDRN serums and creams 2026 (a competing brand's blog): https://www.evenskyn.com/blogs/skin-beautyarticles/best-pdrn-serums-and-creams-2026
- Search Engine Land on the Peec AI citation study: https://searchengineland.com/ai-search-engines-cite-reddit-youtube-and-linkedin-most-study-473138
- Search Engine Land, no universal top source: https://searchengineland.com/ai-citation-data-no-universal-top-source-brands-471285
- Contently, top sources LLMs cite: https://contently.com/2026/04/29/top-sources-llms-cite/
- Adweek, YouTube and Reddit as AI citation sources: https://www.adweek.com/media/youtube-reddit-ai-search-engine-citations/

These were read as search-result summaries, not line by line, and they are information only. Figures taken from them are estimates.
