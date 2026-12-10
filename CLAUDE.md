# carbonenergynexus.com: Carbon Energy Nexus

Static site on GitHub Pages (repo fiopoin/carbonenergynexus-site, branch main, custom domain carbonenergynexus.com via GoDaddy DNS). Same process as fiopoin.com.

## Build
- One JSON file per edition in `content/YYYY-MM-DD.json`; the newest becomes the homepage. Copy the latest file and replace every field.
- `python3 tools/build.py` writes index.html, archive/, calculator.html, frameworks.html, privacy.html, feed.xml, sitemap.xml, robots.txt, llms.txt and the social graphics (social/<date>.png, -story.png, -midday, -evening, captions, social/today.json). Never hand edit generated files; never block crawlers.
- Needs jinja2 and Pillow. Fonts: tools/fonts (Source Serif 4, IBM Plex Sans, OFL).

## Content schema
date, date_long, edition, lead{kicker, headline (under 110 chars), dek, body[3], nexus{electrons, molecules, pore, water}, use[4]{who,text}, sources[]}, signals[6]{label,value,note,source{name,url}}, briefs[4 to 6]{id, lane: Regulation|Capital|Projects|Markets|Water, headline, text, use[2]{who,text}, sources[]}, tracker[]{name, where, type, sector (Carbon storage|Geothermal|Minerals|Hydrogen|Power|Water), stage 1-7, last, url (the project's own official site, verified), source}, voices[2 to 3]{name, role, text (paraphrase), source}, research[2 to 4]{title, by, date, text, url}, minerals{intro, items[5 to 6]{symbol (element symbol such as Nd, Cu, Li, Co, U, Ni, C for graphite; § for policy), name, headline, text, sources[]}}, innovation[3 to 5]{name, org, kind: Academia|Private|Academia and private, date, text, url}, events[]{date (YYYY-MM-DD for sorting), when, type: Carbon|Renewables|Hydrogen|Power|Minerals|Policy|Markets|Water, what, where, url}, calendar[] and calendar_sources[] (legacy; the page shows events when present), social{kicker "Morning: the nexus", headline, points[3], watch, caption}, social_slots{midday{kicker "Midday: the money",...}, evening{kicker "Evening: the world",...}}.
Brief ids "money" and "world" must exist. Tracker stages: 1 Announced, 2 Feasibility, 3 Engineering (FEED), 4 Permits and contracts, 5 FID, 6 Construction, 7 Operating; move a project up only on public evidence. Keep tracked projects day to day and update their "last" line when news moves them. Every tracked project carries its official site in url (WebFetch it once to confirm), so readers can tap through. Track projects beyond CCS too: geothermal, hydrogen, nuclear, storage and mines or refineries for critical minerals.

## Sections added Nov 18, 2026 (fill every day)
- minerals: critical minerals and mining. Cover rare earths every day, plus the biggest moves among copper, lithium, nickel, cobalt, graphite, uranium and minerals policy (export controls, quotas, deals, stockpiles). Each item is sourced and dated.
- innovation: three to five items mixing academia (peer reviewed papers, university releases) and private sector (company launches, first of a kind plants, funding rounds tied to a real milestone). Link straight to the paper or announcement.
- events: upcoming conferences, deadlines and market dates across carbon, renewables (solar, wind, storage), hydrogen, power and minerals, sorted by date, each linked to the organizer's page or a source. Drop past dates each day; keep 12 to 18 entries running at least a year ahead.

## Social variety (Raj, Nov 21, 2026): posts must not look copy pasted
- Design: build.py rotates five layouts (classic, split, stat, editorial, tiles) and six palettes (graphite, paper, deepteal, sand, navy, mist) by date and slot, so the three daily slots never share a layout or palette and each slot changes from the day before. Light and dark mix every day. The stat layout pulls the first number in the points (a year, %, $, GWh, Mt) as a giant figure, so put one strong number in a point when the story has one. Optional per slot override: "design": {"layout": "...", "theme": "..."}; use it only to break an accidental repeat.
- Captions: vary the shape every slot and every day. Rotate the opening (lead with the number, lead with who is affected, a plain question, a contrast such as "X, but Y", or the place and date); vary length (one tight sentence up to three); and rotate the closing line instead of always "More at carbonenergynexus.com" (for example "Full brief: carbonenergynexus.com", "Why it matters for capital and water: carbonenergynexus.com", "Read the nexus angle at carbonenergynexus.com", "Track the project at carbonenergynexus.com", "Today's edition: carbonenergynexus.com"). Never reuse yesterday's opening pattern or closing line for the same slot, and never give two slots on the same day the same closing line.
- Points and watch lines: mix forms (a number, a who, a when, a risk); do not start all three points with the same word type.

## Editorial rules
- Niche: where carbon, energy, water and capital meet (CCS and storage, carbon markets and removals, hydrogen and low-carbon fuels, power and data center load, produced water, brine and the water footprint of energy and carbon, subsurface, policy, project finance, research). Audience: investors, regulators, industry, founders, the public.
- Every fact sourced, dated and linked. Never invent numbers. Paraphrase; at most one short quote per source.
- No em or en dashes as punctuation. Plain, direct, human prose. Politically neutral. General information, not investment advice.
- Social headline under 60 chars, points under 40, caption under 600 with 4 to 6 hashtags; caption first paragraph is the page description (under 300 chars).

## Brand
Wordmark colors: on light, Carbon #1A2226, Energy #D0481E, Nexus #1F7A8C; on dark, Carbon #EEF2F1, Energy #E4572E, Nexus #4FB0C2. Mark: light benzene ring with alternating double bonds; six energy forms at the carbon positions (solar and wind in volt #F2C14E, nuclear and oil and gas in ember #E4572E, hydrogen and geothermal in aquifer #2B8A9E); a water drop (#5FB8E6) at the center. Favicon uses the simple ring with six colored dots and the center drop. Every edition carries a water angle in the lead. Graphite #1A2226, paper #F4F6F5. Files in brand/.

## Schedule
Daily edition publishes at 06:37 Europe/Berlin (23:37 Chicago the evening before). Social posts are scheduled in America/Chicago time (Raj, Nov 19, 2026) and use the Chicago date's edition:
- Midday "the money": 05:37 Chicago. Europe at lunch, the Middle East, Africa and Asia later in the day.
- Evening "the world": 13:47 Chicago. Europe in the evening, the Americas in the afternoon.
- Morning "the nexus" (the lead story): 20:17 Chicago. US evening reading, Asia early morning.
Combined daily order, Chicago time: 05:37 CEN midday, 06:42 FIOPO, 09:27 Utica, 11:42 FIOPO, 12:47 Utica, 13:47 CEN evening, 16:37 Utica, 20:17 CEN morning, 22:32 FIOPO. Keep every post at least 60 minutes from any other brand's.

## Publish and verify
Commit as user "fiopoin" and push to main. Verify the live site in a browser (desktop and phone) after every update before reporting done.

## Search engines (Raj, Nov 19, 2026)
- After every published edition is verified live, notify search engines with IndexNow: WebFetch https://api.indexnow.org/indexnow?url=https://carbonenergynexus.com/&key=ca7ffb21838b9b6b504c81b348ae4879 and then the same with url=https://carbonenergynexus.com/archive/<date>.html. The key file `ca7ffb21838b9b6b504c81b348ae4879.txt` at the site root must stay in place (do not delete or rename it; its value is site.json indexnow_key). A 200 or 202 reply means accepted; a failure here never blocks publishing.
- Google Search Console and Bing Webmaster Tools verification codes go in site.json (google_site_verification, bing_site_verification); the template prints them.
- The homepage title leads with the brand name; archive pages lead with the headline. Footers link the sister sites (FIOPO Intelligence, Carbon Energy Nexus, Utica Midstream, Water Capital Wire at watercapitalwire.com).


- Never name the owner or FIOPO LLC anywhere on the site.

## Story permalinks and news sitemap (Raj, Nov 29, 2026)
- build.py calls tools/permalinks.py, which writes one page per story at news/<date>/<slug>.html (the lead and every brief; on fiopoin the four stories), with NewsArticle and BreadcrumbList schema, a news desk byline, sources, links to the rest of the edition and contextual links to the sister publications. Headlines on the edition pages link to these pages. Never hand edit news/; never rename a published slug (slugs come from the date and headline, so do not edit a headline after the edition is published).
- The build also writes news-sitemap.xml (Google News format, last two days) and adds every story URL to sitemap.xml; robots.txt lists both sitemaps.
- IndexNow after each verified publish: besides the homepage and archive URL, WebFetch https://api.indexnow.org/indexnow?url=<story URL>&key=ca7ffb21838b9b6b504c81b348ae4879 for each of today's news/<date>/*.html pages on https://carbonenergynexus.com/.

## Social formats and reach (Raj, Dec 7, 2026: "they look copy paste each day; try new ways and be creative")
What the numbers said on Dec 7 (FIOPO Intelligence, the oldest of the brand pages): LinkedIn averaged about 40 impressions a post and zero comments ever; Instagram has 14 followers and under one like a post. Posts led by a named company or a deal (Tesla and SpaceX, Sanofi and Insmed, Nvidia's CEO at the Senate) drew 3 to 4 times the impressions of the rest. Tanker attack posts drew almost none on LinkedIn. Every card used the same skeleton (kicker, headline, three bullets, watch), so the feed looked like one post repeated.
- Formats (tools/formats.py): the card's shape now changes with the story. Set "format" on social and on each social_slots entry, and fill that format's data from facts already sourced in the edition:
  - "number": one figure fills the card. Uses stat{value,label}; label is one plain sentence saying what the number is.
  - "versus": two values head to head with bars. "versus": {"title", "a": {"label","value","n"}, "b": {"label","value","n"}, "note"}; value is the text shown, n the plain number for the bar; note is one or two sentences of context.
  - "timeline": three or four dated steps. "timeline": [{"when","what"}], when short ("Dec 9", "Q1 2027", "2029"), what under 60 characters.
  - "question": a real question to the reader with two answers, built to get comments. "question": {"ask" (under 80 characters), "a", "b" (each under 45 characters, both fair, neither a strawman), "fact" (one sourced line)}. Never on deaths, injuries or attacks; politically neutral; no investment calls.
  - "quote": one short attributed line. "quote": {"text" (under 120 characters, exact words from the cited source), "who", "role"}. At most one per day.
  - "classic": the older layouts. Use it only when nothing else fits.
- The three slots of a day must use three different formats, and a slot should not repeat yesterday's format. If "format" is missing, the builder rotates among the formats whose data exists.
- Lead the social slots with companies, deals, prices and decisions people can act on. Use conflict news as the reason something moved, not as the hook.
- Captions, first line: the first 125 characters carry the number or the stake and who it hits; attribution goes in the second sentence. Example shape: "Brent hit $93.05 Monday after Iran said two tankers struck mines near Hormuz." not "Iran's Revolutionary Guards said...".
- When the slot's format is "question", the caption ends with the same question and "A or B?" so the comment prompt matches the card.
- Check the card with Read after every build: nothing clipped, numbers right, the format looks like itself.

## Card design system (Raj approved Dec 7, 2026)
Each site has its own look for the number, versus, timeline and question formats, in tools/cards/<brand>.py (shared helpers in tools/cards/common.py): FIOPO "The Board" (split flap departures board; amber morning, blue midday, green evening), Utica Midstream "The Drawing" (engineering drawing sheet, sheet 1, 2 or 3 of 3), Carbon Energy Nexus "The Element" (periodic table tile on a hexagon lattice), Water Capital Wire "The Waterline" (water fills the card). The three daily posts of a site share its system and change color by slot; never borrow another site's system. build.py tries the brand card first and falls back to tools/formats.py, then the classic layouts, only when the text does not fit. Keep question asks under 80 characters and answers under 45 so the brand card fits. The FIOPO and Water Capital Wire modules are kept in the uticamidstream-site repo under tools/cards/ so those sites can fetch them.

## IndexNow and visit counting (Raj, Dec 7, 2026)
- IndexNow now runs from GitHub Actions (.github/workflows/indexnow.yml): after every push to main it waits for the Pages deploy, then POSTs every new or changed .html page to api.indexnow.org with this site's key (site.json indexnow_key). WebFetch calls to api.indexnow.org fail from the agent (client error), so they never reached the engines; do not rely on them. Check the run under the repo's Actions tab if needed. A manual run (workflow_dispatch) submits the whole sitemap.
- Google ignores IndexNow. Google learns pages from sitemap.xml, news-sitemap.xml and links, and indexing requests in Search Console (about 10 a day per account), which the daily traffic report task makes.
- Visits are counted with GoatCounter (site.json goatcounter = "carbonenergynexus", dashboard https://carbonenergynexus.goatcounter.com). No cookies, no personal data; build.py adds the script to every page, widens the CSP for gc.zgo.at and the counter host only, and switches privacy.html to the GoatCounter wording. Never add other third party scripts.

## Deep story pages (Raj, Dec 7, 2026)
Google leaves short pages that summarize other outlets unindexed. So the story pages carry original analysis that exists nowhere else, printed only on news/<date>/<slug>.html, never on the front page.
- Which stories: the lead and the briefs with ids "money" and "world". Add it to the story object in the content JSON as "deep": {"sections": [{"title", "paras": []}], "sources": [{"name", "url"}]}. Other stories may have one when there is material.
- Length and shape: 300 to 500 words across three or four sections with these titles in this order, skipping one only when there is nothing solid to say: "How we got here" (the decisions, prices or events that led here, with dates), "The numbers in context" (today's figure against last year, the prior period, peers or the market size, each comparison sourced), "Who is exposed" (named companies, regions, buyers, ratepayers or investors and how), "What comes next" (dated catalysts: votes, filings, earnings, start ups, deadlines).
- It is analysis written by the desk, not a longer paraphrase of the main article: bring in at least two sources beyond the story's own (filings, agency data, company releases, earlier reporting) and list them in deep.sources. Every number and claim is sourced and dated; never invent, estimate or round up a figure; if a comparison cannot be sourced, leave it out. Paraphrase; at most one short quote per source. No em or en dashes. Plain, declarative, human prose; no filler, no "in conclusion", no hype. Politically neutral; general information, not investment advice.
- Check one story page with Read or Playwright after the build: the sections print under the story, the sources list merges both sets, nothing is cut off.


## Search engines and AI crawlers (Raj, Dec 8, 2026)
- robots.txt (built by build.py) names and welcomes Google (and Google-Extended for Gemini), Bing (which also feeds DuckDuckGo, Yahoo and Copilot), DuckDuckGo, Apple, Yandex, Seznam, Naver, Petal, OpenAI (GPTBot, OAI-SearchBot, ChatGPT-User), Anthropic (ClaudeBot, Claude-SearchBot, Claude-User), Perplexity, Meta, Amazon, Mistral, You.com, Common Crawl, Cohere and ByteDance, plus a catch-all for any other crawler (xAI names no crawler for Grok, so the catch-all covers it). Never block or remove any of them. llms.txt is the guide for AI assistants.
- fiopoin-site runs .github/workflows/crawler-access.yml every morning (13:17 UTC): it fetches all five sites as each of these crawlers and fails if any is blocked or gets an error. The daily indexing monitor reads its result.

## Spacing in every social post (Raj, Dec 10, 2026)
Raj: "while posting on social media, let's make sure there is spacing between paragraph, after questions, etc." and, of his own edit, "so it looks natural". Applies to every caption, post, article note and comment on every platform.
- Put a blank line between every paragraph, after every question, before and after any list, after a line that introduces a list or question, and before the link line and the hashtags.
- Keep paragraphs to one or two sentences. Never run two different thoughts together in one block.
- List items and answer choices (1. 2. 3. or A: and B:) each get their own line, on consecutive lines. "A or B?" is its own paragraph.
- Posting tasks keep these blank lines exactly as written in social/today.json; after posting, read the post back and confirm they survived.
- build.py prints "WARNING spacing" when a caption breaks this. Fix the caption and rebuild before pushing.
