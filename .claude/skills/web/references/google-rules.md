# Google's Rules For Websites: The Checklist

Written December 7, 2026, in this skill's own words, from the pages below. Nothing here is copied from Google. Every run, `rules.py check` reads these pages again and lists any that Google has updated since this date, so read those before you audit and use the newer rule wherever the two differ.

## The Sources

| Source | What It Is | Address | Read At |
|---|---|---|---|
| Modern Web Guidance | Google Chrome's rules for building websites with current code, kept with the Microsoft Edge, Mozilla Firefox and MDN teams. Version 1.0 came out on November 10, 2026; 1.0.3 on November 30, 2026 | https://developer.chrome.com/docs/modern-web-guidance and https://github.com/GoogleChrome/modern-web-guidance | version 1.0.3 |
| Modern Web Guidance: modernizing old code | How it finds old code in an existing site (`legacy-scan`) | https://developer.chrome.com/docs/modern-web-guidance/modernization-workflow | updated 2026-11-10 |
| Google Search Essentials | What makes a page eligible to show in Google | https://developers.google.com/search/docs/essentials | updated 2025-12-10 |
| Technical requirements | The minimum Google needs to list a page | https://developers.google.com/search/docs/essentials/technical | updated 2025-12-18 |
| Spam policies | What gets a page ranked lower or dropped | https://developers.google.com/search/docs/essentials/spam-policies | updated 2026-11-23 |
| SEO Starter Guide | Google's basics for being found and getting the click | https://developers.google.com/search/docs/fundamentals/seo-starter-guide | updated 2026-12-01 |
| Page experience | Speed, phones, security and pop-ups | https://developers.google.com/search/docs/appearance/page-experience | updated 2026-09-22 |
| Core Web Vitals | The three speed measures and their lines | https://developers.google.com/search/docs/appearance/core-web-vitals | updated 2025-12-10 |
| Helpful content | Writing for people first | https://developers.google.com/search/docs/fundamentals/creating-helpful-content | updated 2026-10-05 |
| Title links and snippets | How Google picks the title and the line under it | https://developers.google.com/search/docs/appearance/title-link and https://developers.google.com/search/docs/appearance/snippet | updated 2025-12-10 and 2026-04-20 |
| Local business details | Business details in a form Google reads | https://developers.google.com/search/docs/appearance/structured-data/local-business | updated 2026-09-08 |
| JavaScript and Search | How Google reads pages built with scripts | https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics | updated 2026-03-04 |

**Say this plainly when it comes up.** Modern Web Guidance is new, and it is about how a site is built: current HTML, CSS and JavaScript, speed and accessibility. It is not Google's ranking formula, and nobody outside Google has that. Search Essentials and the SEO Starter Guide are Google's rules for being found and shown, and they are older but kept up to date. Google says itself that meeting them makes a page eligible, not guaranteed to rank. Page speed counts for ranking, but as one signal among many.

## The Rules, In Order Of What Stands Between A Search And A Click

Each rule has an id that `audit.py` and the report use. The group says how much it costs the click: a page Google cannot list gets no click at all; a weak title loses the click in the results; a slow or broken phone page loses the visitor after the click; then clarity; then old code that slows and weakens everything above.

### Google Can Find And List It

- **R01** Google is allowed in. robots.txt does not block the site or pages people search for. (Technical requirements)
- **R02** Every page loads with a success answer, and no link leads to an error page. Fix a gone page with a permanent redirect to the closest live one. (Technical requirements)
- **R03** No page you want found carries a noindex tag. A noindex left on after a build is common. (Technical requirements)
- **R04** The words are in the page Google receives, not only built later by scripts. Google can run scripts but does it later and less reliably. (JavaScript and Search)
- **R05** One address for each page. Duplicates send to one with a redirect, or name the real one with a canonical tag. (Starter Guide)
- **R06** A sitemap lists the pages. Google says it helps and is not required. (Starter Guide)
- **R07** Every page is reached by ordinary links from other pages. (Search Essentials)

### What Shows In The Search Results

- **R10** Each page has its own title: clear, unique, says what the page offers, can carry the business name and place. Around 60 characters before it gets cut. (Starter Guide, title links)
- **R11** Each page has its own short summary: one or two sentences on what the page gives the visitor. Google may still choose its own text. (Starter Guide, snippets)
- **R12** The business details (name, address, phone, hours, kind of business) are written in structured data on the home page, from facts the owner confirms. (Local business details)
- **R13** Page addresses use words, not codes. (Starter Guide)

### Fast And Easy On A Phone

- **R20** Pages are built for phone screens: a viewport line, and nothing wider than the screen. (Page experience)
- **R21** Pages are served over https, and load nothing over plain http. (Page experience)
- **R22** The main content appears within 2.5 seconds (Largest Contentful Paint). (Core Web Vitals)
- **R23** Nothing jumps while loading: under 0.1 layout shift. Every picture has its width and height. (Core Web Vitals; Modern Web Guidance performance guides)
- **R24** The page responds quickly: under 200 milliseconds to a tap for real visitors (Interaction to Next Paint), and no script holding up the first paint. (Core Web Vitals; Modern Web Guidance script priority)
- **R25** Pages and pictures are light: pictures sized to how they show, in WebP or AVIF, the first one loaded first and the rest loaded as people scroll. (Modern Web Guidance image priority and image delivery guides)
- Not checked by a script: pop-ups that cover the page (intrusive interstitials) and ads that crowd the content. Look for them in the screenshots and say so if you see one. (Page experience)

### Clear For People

- **R30** One main heading that says what the page is. Google's guide says to put the words people search in the title and the main heading. (Search Essentials)
- **R31** Each page says enough to help someone decide. There is no word count Google wants; a page that barely says anything rarely helps. Never pad it with invented claims. (Helpful content)
- **R32** Pictures have a short description (alt text). (Search Essentials, Starter Guide)
- **R33** Link words say where the link goes, not "click here". (Starter Guide)
- **R34** Text is big enough to read on a phone without zooming. (Page experience)

### Built With Current Code

- **R40** No script library from years ago (for example jQuery before 3.5). The browser now does most of that natively. (Modern Web Guidance)
- **R41** No document.write. (Modern Web Guidance)
- **R42** No retired HTML tags (font, center, marquee and others) and no tables used for page layout. (Modern Web Guidance)
- **R43** No workarounds for Internet Explorer. (Modern Web Guidance, responsible fallbacks)
- **R44** No scripts written into the page's tags (onclick and the like). (Modern Web Guidance security)
- **R45** Scripts from other servers are checked with an integrity value, and nothing loads from polyfill.io. (Modern Web Guidance, secure external subresources)
- **R46** Every form box has a label and the right autocomplete setting. (Modern Web Guidance forms and accessibility)
- **R47** Keyboard users can see where they are: a visible focus outline. (Modern Web Guidance accessibility)
- **R48** People can zoom: no user-scalable=no. (Modern Web Guidance, respect text scale)
- **R49** Each page says its language. (Accessibility)
- **R50** Google's own scan (`legacy-scan`) finds none of the old patterns it knows. It covers about a fifth of the guide's roughly 200 guides, the ones where old code can be spotted for certain. Without Node.js, `audit.py` checks a few of the same patterns itself. (Modern Web Guidance modernization workflow)

## Rules For The Rebuild Itself

These come from the spam policies and helpful content pages, and they bind every page you write:

- Never invent a fact, review, price, award, licence or guarantee. Carry the owner's own words, or ask.
- Never make many near-identical pages for towns or keywords (doorway pages), and never mass-produce pages with no value. A page earns its place by helping someone.
- Never hide text or links, and never show Google something different from what visitors see.
- Never copy a rival's words.
- Keep every old address working: a permanent redirect from each old page to its new one.
