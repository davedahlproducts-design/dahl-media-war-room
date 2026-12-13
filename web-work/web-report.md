# Website Check: myglassierskin.com

Read 2026-12-13. **18 of 31** of Google's rules passed, 2 not checked.

## Fix First

1. **9 Pages Have No Summary Of Their Own For Google** (What Shows In The Search Results, 9 pages, home page included, fixed in the rebuild). 9 pages have no description. Google then picks a line from the page, often one that does not sell the click. Fix: Write one or two plain sentences for each page: what it offers and why choose you. About 150 characters. Source: SEO Starter Guide, https://developers.google.com/search/docs/fundamentals/seo-starter-guide
2. **1 Page Hidden From Google** (Google Can Find And List It, 1 page, fixed in the rebuild). This page carries a noindex tag, so it cannot show up in search. It looks like a page you want found. Fix: Remove the noindex tag from each, unless it is hidden on purpose. Source: Search Essentials: technical requirements, https://developers.google.com/search/docs/essentials/technical
3. **31 Titles Too Long Or Too Short** (What Shows In The Search Results, 31 pages, home page included, fixed in the rebuild). 30 titles will likely be cut off in Google; 1 title says very little. Fix: Keep each title clear and under about 60 characters. Source: SEO Starter Guide, https://developers.google.com/search/docs/fundamentals/seo-starter-guide
4. **7 Pages Jump Around While Loading** (Fast And Easy On A Phone, 7 pages, home page included, fixed in the rebuild). On 7 pages, pictures have no width and height set, so the page jumps as each one arrives and people tap the wrong thing. Fix: Give every picture its width and height, and keep space for anything that loads late. Source: Core Web Vitals, https://developers.google.com/search/docs/appearance/core-web-vitals
5. **1 Broken Page On Your Site** (Google Can Find And List It, 1 page, fixed in the rebuild). 1 address answer with an error, and 1 is linked from your own pages. Google drops error pages, and a visitor who clicks lands on a dead end. Fix: Bring each page back, or send its address to the closest live page with a permanent redirect. The rebuilt site has no broken links. Source: Search Essentials: technical requirements, https://developers.google.com/search/docs/essentials/technical
6. **12 Pages That Nothing Links To** (Google Can Find And List It, 12 pages, fixed in the rebuild). Google finds pages through links. A page no other page links to looks unimportant, and may not be found. Fix: Link to each from a related page. The rebuilt site links every page from its menu or a related page. Source: Search Essentials, https://developers.google.com/search/docs/essentials
7. **10 Summaries Too Long Or Too Short** (What Shows In The Search Results, 10 pages, fixed in the rebuild). Too long gets cut off, and too short says little. Fix: Aim for about 150 characters. Source: SEO Starter Guide, https://developers.google.com/search/docs/fundamentals/seo-starter-guide
8. **12 Pages Without One Clear Main Heading** (Clear For People, 12 pages, fixed in the rebuild). 12 pages have several. Google's guide says to put the words people search in the title and the main heading. Fix: One heading at the top of each page that says what it is. Source: Search Essentials, https://developers.google.com/search/docs/essentials
9. **47 Pages Run Scripts From Other Sites Unchecked** (Built With Current Code, 47 pages, home page included, fixed in the rebuild). Scripts from other companies' servers run with no check that they are what you expect. If that server is ever changed, so is your site. Fix: Remove the ones you do not need, and lock the rest with an integrity check. Source: Modern Web Guidance, https://developer.chrome.com/docs/modern-web-guidance
10. **47 Pages Carry Workarounds For Internet Explorer** (Built With Current Code, 47 pages, home page included, fixed in the rebuild). Code written for browsers retired years ago. It does nothing now except add weight. Fix: Remove it. Source: Modern Web Guidance, https://developer.chrome.com/docs/modern-web-guidance
11. **47 Pages Put Scripts Inside The Page's Tags** (Built With Current Code, 47 pages, home page included, fixed in the rebuild). Code like onclick written into the page's tags. Google's guide moves this into separate files, which also lets the site turn on stronger security. Fix: Move it into a script file, or drop it. The rebuilt site has none. Source: Modern Web Guidance, https://developer.chrome.com/docs/modern-web-guidance
12. **1 Page Barely Says Anything** (Clear For People, 1 page, your words). Google has no word count target, but a page that says almost nothing rarely helps anyone, and rarely shows up. Fix: Say what a customer needs to know: what it is, who it is for, what it costs or how it works, and what to do next. Only facts you confirm; nothing made up. Source: Helpful content, https://developers.google.com/search/docs/fundamentals/creating-helpful-content
13. **12 Pictures With No Description** (Clear For People, 1 page, fixed in the rebuild). Across 1 page. Google cannot see a picture, and neither can someone using a screen reader. Fix: Add a short plain description to each picture. Source: SEO Starter Guide, https://developers.google.com/search/docs/fundamentals/seo-starter-guide
14. **1 Page Uses Link Words Like Click Here** (Clear For People, 1 page, fixed in the rebuild). Google's guide says link words should say what the linked page is. Click here tells nobody anything. Fix: Write the link as what it leads to, like See our whitening prices. Source: SEO Starter Guide, https://developers.google.com/search/docs/fundamentals/seo-starter-guide

## Every Rule

### Google Can Find And List It
- R01 Google is allowed to read the site: pass
- R02 Every page loads, with no broken pages or links: fail, 1 of 50
- R03 No page you want found tells Google to hide it: fail, 1 of 48
- R04 The words are in the page, not only built by scripts: pass
- R05 One address for each page: pass
- R06 A sitemap lists the pages: pass
- R07 Every page is linked from the rest of the site: fail, 12 of 47

### What Shows In The Search Results
- R10 Every page has its own clear title: fail, 31 of 47
- R11 Every page has its own short summary for the results: fail, 19 of 47
- R12 The business details are written in a form Google reads: pass
- R13 Page addresses use words, not codes: pass

### Fast And Easy On A Phone
- R20 Pages are built for phone screens: pass
- R21 Pages are served securely: pass
- R22 The main content appears within 2.5 seconds: not checked
- R23 Nothing jumps around while the page loads: fail, 7 of 47
- R24 The page responds quickly, with no scripts holding it up: pass
- R25 Pages and pictures are light enough for a phone: pass

### Clear For People
- R30 Each page has one main heading that says what it is: fail, 12 of 47
- R31 Each page says enough to be useful: fail, 1 of 47
- R32 Pictures have a short description: fail, 1 of 47
- R33 Link words say where the link goes: fail, 1 of 47
- R34 Text is big enough to read on a phone: not checked

### Built With Current Code
- R40 No script library from years ago: pass
- R41 No document.write: pass
- R42 No retired HTML tags or table layouts: pass
- R43 No workarounds for retired browsers: fail, 47 of 47
- R44 No scripts written inside the page's tags: fail, 47 of 47
- R45 Scripts from other sites are checked before they run: fail, 47 of 47
- R46 Forms have labels and fill themselves in: pass
- R47 Keyboard users can see where they are: pass
- R48 People can zoom in: pass
- R49 Each page says its language: pass
- R50 Google's own scan finds no old patterns: pass

## What This Could Not See

- I ran out of time for the site's style and script files, so their sizes are partly missing.
- The site has more than 40 of its own style and script files; I read the first 40.
- No Search Console numbers, so fixes are ranked by how much each kind of problem costs a click, not by your own traffic.
- Speed was measured on this computer, once per page, the way Google's lab test does it. Google's own scores and real visitors' speed come with a free PageSpeed key.
- Google's own scanner for old code needs Node.js, so only the old patterns this check reads itself are listed.
