# Site Builders: Where Each Fix Goes

For Claude: run `apply.py paste` first, so every approved change is written out ready to paste. Then take one change per message: name the page, give the exact text in a code block they can copy, give the clicks below, and wait for "done". After each one, re-read that page with `crawl.py <page address> --max-pages 1 --no-code --out web-work/recheck.json` and say whether the new title or summary is live. If a screen looks different, ask what they see, and read the builder's current help page with your web fetch tool.

Checked December 7, 2026, against each builder's own help page. Search the help site for the page name to open it.

## Webflow

Source: Webflow's help page "Add SEO title and meta description", at https://help.webflow.com

1. Open the site in the Webflow Designer.
2. Open the **Pages** panel, hover the page, and click its settings (the gear).
3. Under **SEO settings**, paste the new text into **Title tag** and **Meta description**.
4. Click **Save**, then **Publish** the site. Webflow says changes only go live once the site is published.

Webflow says adding this needs a paid Site plan or a paid Workspace.

## Shopify

Source: Shopify's help page "Adding keywords for SEO to your Shopify store", at https://help.shopify.com

A page:
1. In the Shopify admin, go to **Online Store**, then **Pages**, and click the page.
2. In **Search engine listing preview**, click **Edit website SEO**.
3. Paste the title into **Page title** and the summary into **Description**.
4. Click **Save**.

The home page: **Online Store**, then **Preferences**, then the **Social sharing image and SEO** section; paste both, then **Save**.

Picture descriptions: the same help page, section **Set image alt text**.

## Squarespace

Sources: Squarespace's help pages "Editing page titles" and "Add SEO descriptions to your site, pages, and products", at https://support.squarespace.com

1. Open the **Pages** panel.
2. Hover the page and click the gear beside its name.
3. Click the **SEO** tab. Paste the title into **SEO Title** and the summary into **SEO Description**.
4. Click **Save**. Repeat for each page.

Squarespace says a home page has no SEO title of its own; its title comes from the site's settings. On version 7.0 sites the description box is in the **General** tab instead.

## Wix

Source: Wix's help page "Adding SEO Title Tags and Meta Descriptions to Your Pages", at https://support.wix.com

1. Open the site in the Wix editor.
2. Click **Pages & Menu** on the left.
3. Click the **More Actions** icon beside the page, then **SEO basics**.
4. Paste the title into **Title tag (title in search results)** and the summary into **Meta description (description in search results)**.
5. Click **Publish** at the top right.

Wix has more than one editor; the help page shows the steps for each. Ask which one they see if the buttons differ.

## Anything Else

Search the web for the builder's name with "page title meta description", read its own help page, and turn it into steps like the ones above. Never guess a button name.
