# Google PageSpeed Key: Click By Click

Optional, free, about 10 minutes. It adds Google's own speed and quality scores for each page, its list of failed checks, and, for pages with enough visitors, real Chrome users' speed. Without it, speed is measured on this computer only.

Checked December 7, 2026:
- PageSpeed Insights API, getting started: https://developers.google.com/speed/docs/insights/v5/get-started ("The API can be used with or without an API key, although a key is recommended")
- Making a key: https://cloud.google.com/docs/authentication/api-keys (Credentials page, Create credentials, API key, then restrict it)

Why a key: without one, every request shares Google's public allowance, which is often used up. On December 7, 2026 a request with no key was refused that way. A key of their own has its own daily allowance, far more than a site check uses, and Google charges nothing for this API.

For Claude: one step per message, wait for "done", and say what the screen should show. If a button has moved, ask what they see. Never ask for the key in chat.

1. Open https://console.cloud.google.com and sign in with any Google account. If it asks them to agree to the terms, they tick the box and click **Agree and continue**. No card is needed for this.
2. At the top left, beside the Google Cloud logo, there is a project picker. Click it, then **New project**, name it `website check`, and click **Create**. Wait a few seconds, then pick that project in the same picker.
3. Open https://console.cloud.google.com/apis/library/pagespeedonline.googleapis.com . The page says **PageSpeed Insights API**. Click **Enable**.
4. Open https://console.cloud.google.com/apis/credentials . Click **Create credentials**, then **API key**.
5. If it asks for restrictions now, or after it shows the key, choose **Restrict key** and, under **API restrictions**, tick only **PageSpeed Insights API**, then **Save** (or **Create**). A key limited this way can only ask for speed reports.
6. Copy the key. Run `<python> -I <scripts>/setup_state.py keys-file` and give them the line it prints to open the key file. They remove the `#` before `PAGESPEED_API_KEY=`, paste the key after the `=`, and save. Not in the chat. If it lands in the chat, tell them to delete that key on the Credentials page and make a new one.
7. Prove it: `<python> -I <scripts>/speed.py --url <their home page> --no-local --out web-work/speed-test.json`. It prints Google's scores for the page, or says plainly what Google refused. Then `setup_state.py mark pagespeed done`.
