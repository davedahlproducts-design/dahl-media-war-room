# Cloudflare And The Other Tools: Exact Steps

One step per message. Wait for "done" before the next one. If a screen looks different, ask what they see and work it out with them. Never ask for a key, a password or a code in the chat.

Checked November 2026 against Cloudflare's and Netlify's own pages:
- Cloudflare Pages, free plan: https://www.cloudflare.com/products/pages/ ("All plans come with unlimited sites, seats, requests, and bandwidth.")
- Pages limits: https://developers.cloudflare.com/pages/platform/limits/ (20,000 files and 25 MiB per file on the free plan, 100 sites per account)
- Upload by hand or with Wrangler: https://developers.cloudflare.com/pages/get-started/direct-upload/ (drag and drop takes up to 1,000 files)
- Making the key: Cloudflare's guide "Use Direct Upload with continuous integration", in the Pages docs, section "Generate an API Token"
- Account ID: https://developers.cloudflare.com/fundamentals/account/find-account-and-zone-ids/
- Your own domain: https://developers.cloudflare.com/pages/configuration/custom-domains/
- Going back to an older version: https://developers.cloudflare.com/pages/configuration/rollbacks/

## A. Make The Cloudflare Account

1. Open https://dash.cloudflare.com/sign-up, type an email and a password, and click **Create Account**. The plan this uses is the free one.
2. Open the email Cloudflare sends and click the link to confirm.
3. Prove it: they tell you they can see the Cloudflare dashboard. Run `<python> -I <scripts>/setup_state.py mark cloudflare done`.

What it gets them: a free place to put the site, at an address ending in `.pages.dev`, with no limit on visitors.

## B. Publish By Hand (The Short Version, And Every First Time Without A Key)

Run `<python> -I <scripts>/publish.py zip --site <folder>` first. It makes `<folder name>-upload.zip` beside the site folder and leaves out drafts and notes. Tell them where it is.

The first time:

1. In the Cloudflare dashboard, open **Workers & Pages** from the menu on the left.
2. Click **Create application**, then the Pages option (it may say **Get started**), then **Drag and drop your files**. Cloudflare shows Workers first on some screens; if they do not see a Pages choice, ask what they see.
3. Type a name for the site. Small letters and dashes, like the business name. This becomes the address: `the-name.pages.dev`.
4. Drag the upload zip from the folder onto the box, then click **Deploy site**.
5. They tell you the address it shows. Save it in `site.json` as `live_url`, and the name as `cloudflare_project`. Then run `<python> -I <scripts>/publish.py record-manual --site <folder>`.

Every time after that:

1. **Workers & Pages**, then click the site's name.
2. Click **Create a new deployment**, choose **Production**, drag the new upload zip in, and click **Save and Deploy**.
3. When they say done, run `<python> -I <scripts>/publish.py record-manual --site <folder>`.

Dragging the file in is their approval, so the hand route needs no code.

## C. Install Node.js (Full Version Only)

Node.js runs Cloudflare's own upload tool, Wrangler, so Claude can publish for them.

- Windows: ask first, then run `winget install -e --id OpenJS.NodeJS.LTS`. If winget is missing or it fails, send them to https://nodejs.org, the button for the LTS version, and the installer with every default.
- Mac: `brew install node` if they have Homebrew, otherwise the same https://nodejs.org installer.

A new session may be needed before `node` is found. Prove it: `node --version` prints a version. Run `<python> -I <scripts>/setup_state.py mark node done`.

The first publish uses Wrangler version 4: a copy already installed on the computer if there is one, otherwise it downloads the newest release at that moment. It is Cloudflare's own tool and it is not pinned to one exact release, so they are trusting Cloudflare's updates.

## D. Make The Upload Key And Find The Account ID (Full Version Only)

1. Run `<python> -I <scripts>/setup_state.py keys-file`. It makes the key file, or adds two Cloudflare lines to the end of the one they have, and prints the exact way to open it. Have them open it now and leave it open.
2. In the Cloudflare dashboard, open the **API Tokens** page: click the person icon at the top right, then **My Profile**, then **API Tokens**. Cloudflare also offers it under **Manage Account**, then **API Tokens**. Either works.
3. Click **Create Token**. Under **Custom Token** click **Get started**.
4. In **Token name** type `Website publishing`.
5. Under **Permissions**, set the three boxes to **Account**, **Cloudflare Pages**, **Edit**. Nothing else. This key can only publish websites in this account. It cannot change their domain, their email or billing.
6. Click **Continue to summary**, then **Create Token**. Cloudflare shows the token once. They copy it.
7. In the key file, they remove the `#` at the start of the `CLOUDFLARE_API_TOKEN=` line and paste the token after the `=`. Not in the chat. If it landed in the chat, have them delete that token on the API Tokens page and make a new one.
8. For the account ID: on the dashboard home page, press **Ctrl and K** together (on a Mac, **Cmd and K**), type `Copy account ID`, and click the result. It is copied. It is also shown on the **Workers & Pages** page.
9. In the key file, they remove the `#` from the `CLOUDFLARE_ACCOUNT_ID=` line, paste it after the `=`, and save the file.
10. Prove it: run `<python> -I <scripts>/setup_state.py check-cloudflare`. It only reads. It says the key works and lists their Pages sites, or says plainly what is wrong.

Then offer once: `<python> -I <scripts>/setup_state.py deny-rule` shows a rule that keeps Claude's own file tools out of the key file and the approval code. Add it with `--add` only on a yes.

## E. Use Their Own Domain Name (Optional)

They need a domain they own. If they do not have one, they can buy one through Cloudflare's registrar (https://www.cloudflare.com/products/registrar/) or any company they like. An ordinary name usually costs about $10 to $12 a year (Cloudflare's own guide: https://www.cloudflare.com/learning/dns/how-much-does-a-domain-name-cost/). Cloudflare's registrar charges what the registry charges, with no markup. Buying anything is their decision and their card; Claude never buys.

1. **Workers & Pages**, click the site's name, then the **Custom domains** tab.
2. Click **Set up a domain**, type the address (for example `www.yourbusiness.com`), and click **Continue**.
3. Follow what Cloudflare shows. For a `www.` address at another company, Cloudflare gives one record to add there, and the owner adds it in that company's settings. For the bare name without `www.`, Cloudflare needs to run the domain's settings itself: it walks them through changing the domain's nameservers. That moves where all the domain's settings live, including email records, so tell them to check their email still works afterwards, and to ask the company that hosts their email if they are unsure.
4. When Cloudflare shows the domain as active, put it in `site.json` as `domain`. The next `check.py` run writes the sitemap with the real address.

Their old site, on Wix, Squarespace or anything else, stays up until the domain points at the new one. Nothing is cancelled for them; tell them to cancel the old plan themselves only after the new site is live at their domain.

## F. Go Back To An Older Version

1. **Workers & Pages**, click the site's name, then **Deployments**.
2. In **All deployments**, click the three dots beside the version they want, then **Rollback to this deployment**, and confirm. The live site changes at once.

This changes only what is live, not the folder. Tell Claude afterwards so the folder can be brought back in line.

## What Each Piece Costs

Cloudflare Pages: free. Node.js and Wrangler: free. A domain: about $10 to $12 a year for an ordinary name. Nothing in this skill spends money.

## Why Cloudflare And Not Netlify

Netlify also has a free plan, checked November 2026 at https://www.netlify.com/pricing/: 300 credits a month, each publish costs 15 credits and each GB of visitors 20, and when the credits run out every site on the account pauses until the next month. New free sites also show a "Powered by Netlify" badge unless it is switched off. Cloudflare's free plan has no visitor limit, which suits a business site better. If someone already uses Netlify, the same folder works there by drag and drop: unzip the upload file and drag that folder in, following Netlify's own steps at https://docs.netlify.com/manage/projects/add-new-project/ . Claude publishes by itself only to Cloudflare.
