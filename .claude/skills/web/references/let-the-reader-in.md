# Let The Reader In: Click By Click

Optional. Use this only when `crawl.py` printed `SITE TURNED THE READER AWAY`. Many small business hosts close the connection, or answer 403, 429 or 503, for any automated reader. That is the site's own rule, and this skill never gets round it: it never changes the name it reads under and never retries in disguise. The reader always says who it is: `WebSkillCrawler`. The owner can let it in, check the whole site, then close the door again.

For Claude: offer this once, after the report from the pages Claude's own reader could see. One step per message, wait for "done". Never ask for a password in chat. If a screen looks different, ask what they see and read the provider's current help page with your web fetch tool.

Checked December 7, 2026:
- Cloudflare, create an IP access rule: https://developers.cloudflare.com/waf/tools/ip-access-rules/create/ (Security rules, Create rule, IP access rules)
- Wordfence, firewall options: https://www.wordfence.com/help/firewall/options/ (Allowlisted IP addresses that bypass all rules; Wordfence warns that a home internet address changes, so remove it afterwards)

## First: Their Own Internet Address

The reader runs on their computer, so the simplest safe opening is for their own internet address, for an hour. Ask them to search Google for `what is my ip` in their browser and tell you the number it shows. That number is not secret, but it is theirs: use it only in the steps below, and write it nowhere else.

## Their Site Is Behind Cloudflare

(The crawl's answer often mentions Cloudflare, or their domain's settings live in a Cloudflare account.)

1. Log in at https://dash.cloudflare.com and click their website.
2. Open **Security rules** (under Security in the left menu).
3. Click **Create rule**, then **IP access rules**.
4. In **IP, IP range, country name, or ASN**, type their internet address. For **Action**, choose **Allow**. For **Zone**, choose this website only. In the note, type `Website check, remove after`.
5. Click **Create**. Then run the crawl again.
6. Afterwards, back in **Security rules**, delete that rule. Remind them; it is the door closing again.

## Their Site Is WordPress With Wordfence

1. In WordPress, open **Wordfence**, then **Firewall**, then **All Firewall Options**.
2. Find **Allowlisted IP addresses that bypass all rules**, add their internet address on its own line, and click **Save Changes**.
3. Run the crawl again.
4. Afterwards, remove the address and save. Wordfence itself warns that a home address changes and should not stay on the list.

## Any Other Host, Or They Are Not Sure

Write them this message to send to their web host's support, filled in, and wait for the reply:

> Hello. I want to run a check of my own website, [their website]. Your firewall is closing the connection for the checking tool, which identifies itself as "WebSkillCrawler" and reads about one page a second, following robots.txt. Could you allow it for my site for today, or allow my own internet address, [their internet address], for an hour? Thank you.

## After

Run `crawl.py` again from step 2 of SKILL.md. When it prints `CRAWL FINISHED`, run the rest of the steps as usual: every rule is checked, and the report no longer says "Not checked". If it is turned away again, say so plainly and keep the report from the pages already read.
