# Website outreach pipeline: daily runbook

Owner: Joaquin (joaquinv8i). Each run: find 5 new US local businesses with no website and a public email,
build each a preview site, publish it here, write a cold email as a Gmail DRAFT, update the tracker,
and send follow-ups for earlier leads. Since 2026-12-08 the pipeline SENDS the emails itself (Joaquin's decision).

## Hard rules
- **US businesses only.** Cold email to US businesses is legal under CAN-SPAM with a real sender, physical address and opt-out (all in the template).
- **Send email, but only when every check passes.** Send each cold email and due follow-up from Gmail. If anything is uncertain (a check failed, a fact can't be confirmed, the address looks wrong), leave that one as a draft instead and flag it in the report. Never email anyone marked "Replied", "Not interested", "Sold", bounced, or with no US address. At most 5 new cold emails per run plus due follow-ups. Never delete or edit sent mail.
- Only state a Google rating in an email if it came from Google or a source that explicitly labels it as Google reviews (e.g. Birdeye). Otherwise leave the rating out of the email.
- **Never invent facts.** Prices, hours, services, staff names and menu items come only from the Google listing, Google reviews, the business's own Facebook/booking/delivery pages, or Nextdoor. If unknown, leave it out and note it in the tracker. No invented reviews, quotes or testimonials.
- **Exactly 5 new businesses per run** (fewer only if not enough qualify; report that).
- **No duplicates.** Skip any business already in the tracker sheet or in `_pipeline/businesses/`.
- Every site shows the banner "Preview made for X. Not the official site yet." and `noindex`.

## 1. Find candidates
Best method: search for Facebook business pages that list a Gmail address. A Gmail address is a strong sign of no website.
- WebSearch (mode "extended"): `"@gmail.com" <trade> <City> <ST> facebook`
- Rotate trade × city each run. Never reuse a trade+city pair from `_pipeline/searched.txt`, and append each pair you use.
  - Trades: barber shop, nail salon, hair salon, tailor/alterations, mobile mechanic, auto repair, custom cakes/bakery, taqueria/Mexican restaurant, soul food, Caribbean restaurant, food truck, dog grooming, mobile pet grooming, house cleaning, lawn care/landscaping, handyman, painter, pressure washing, mobile detailing, photographer, tattoo shop, florist, upholstery, shoe repair, locksmith, appliance repair, junk removal, mobile notary, braiding salon, lash studio
  - Cities: mid-size US cities first (e.g. Dayton, Toledo, Tulsa, Knoxville, Columbus, Fresno, El Paso, Albuquerque, Wichita, Omaha, Des Moines, Little Rock, Jackson MS, Birmingham, Chattanooga, Greenville SC, Spokane, Boise, Bakersfield, Stockton, Corpus Christi, Lubbock, Shreveport, Baton Rouge, Mobile AL, Montgomery, Savannah, Lexington, Louisville, Fort Wayne, Grand Rapids, Akron, Syracuse, Rochester NY, Allentown, Richmond, Norfolk, Columbia SC, Augusta, Macon, Pensacola, Tallahassee, Lakeland, Springfield MO, Topeka, Amarillo, Tucson, Reno, Fresno, Modesto)
- Facebook intro snippets show: category, address, phone, email, website field. A listed website (other than a dead `*.business.site` or a booking-only page) means **disqualified**.

## 2. Qualify (all must pass)
1. Real email shown publicly by the business (Facebook intro, booking page, Nextdoor).
2. **No website:** WebSearch `"<Business Name>" <City>` and check results for an own domain (example.com). Directory sites (Yelp, MapQuest, BBB, Fresha, Booksy, Poyst, Wheree) don't count. If any own domain appears, disqualify.
3. Google listing exists (`places_search` "<name> <address/city>"), rating **≥ 4.5** with **≥ 20 reviews**, not permanently closed.
4. Not already in the tracker or `_pipeline/businesses/`.
Record why each rejected candidate failed (for the run report).

## 3. Gather facts
From `places_search`: address, phone, rating, review count, weekday hours, 5 reviews. From the Facebook intro: description, email.
Optional WebSearch for a booking page (Booksy/Fresha/Setmore/Square) or delivery menu (DoorDash/Uber Eats/Grubhub). These give **real prices**; include them if found.
Derive services or menu items only from these sources. Staff first names from reviews are fine in emails, but not on the site.

## 4. Photos (stand-ins)
WebFetch `https://unsplash.com/s/photos/<term>` with prompt "List up to 8 FREE photos (images.unsplash.com, not Unsplash+/plus.unsplash.com) with exact image base URLs and descriptions". Use 3-4 IDs (the part after `photo-`). Free license only.

## 5. Design (skills: design-taste, ui-ux-pro-max-full, conversion-copywriting, web-motion-kit)
- Run the ui-ux-pro-max-full design-system search: `python3 scripts/search.py "<trade> <keywords>" --design-system --motion 2 --variance 3 --json`
- Take palette + font pairing from the database. Override per design-taste: no violet/lavender accent unless it's the client's brand; place businesses get square corners (radius 0); services get radius 8px.
- If the database has no match (e.g. "barber"), search `--domain color` with a related term (e.g. "sports team bold") and say so in the report.
- Check contrast with `python3 _pipeline/contrast.py <fg> <bg>`. Every text/background and button pair must be **≥ 4.5**.
- Copy rules (design-taste): h1 = category + place ("Barbershop on Valley Street, Dayton"); sentence case; no em dashes; no banned words; one CTA wording used everywhere; no exclamation marks.

## 6. Data file
Write `_pipeline/businesses/<slug>.json`. Copy an existing file as the template (e.g. `jessicakes.json` for order-based businesses, `gm-tailoring-alterations.json` for shops, `hughes-mobile-auto-repair.json` for mobile services). Fields:
tz (IANA), slug, kind ("place" | "service"), name, h1, sub, cta [label, url|null], phone (+1XXXXXXXXXX), phone_disp, sms, email, instagram, address, area, rating, reviews, hours (Mon-first list of [open, close] 24h or null, or null if unknown), menu_h, menu_intro, menu [[category, [[item, duration|null, price|null], ...]], ...], steps (3 × [title, text]), good (2-3 bullets), faq (4 × [q, a]), photos (Unsplash IDs), pal {bg, ink, soft, line, brand, on, acc}, fonts [Google Fonts family strings], hfont, bfont, radius, optional book_h.

## 7. Build, check, publish
```
pip install --break-system-packages -q playwright   # first run in a fresh session
python3 _pipeline/build_site.py _pipeline/businesses .
python3 _pipeline/check_sites.py <slug>.html ...      # must print "OK" for every file
git add -A && git commit -m "Add previews: <names>" && git -c push.negotiate=true push
```
Live URL: `https://joaquinv8i.github.io/site-previews/<slug>.html` (Pages publishes from main in about a minute).

## 8. Cold emails (one per business; send)
Subject: `website for <business name lowercase>`. Spanish + English version for Hispanic-owned food businesses.
Body template (plain text, under 160 words):
```
Hi <first name if known>,

I came across <Business> on Google: <rating> stars from <reviews> reviews<, + one specific real detail from reviews>. But when someone searches for you, there's no website to land on<, just Facebook / the map listing>.

So I built you a preview: <live URL>

It shows <2-3 real things on the site>, and it works on phones.

It's just a preview, so a few things are missing. <What's missing: prices / hours / photos>. If you send me <those> and anything I got wrong, I'll fix it and send you the updated version.

If you like it, I can have it live on your own web address within 7 days, and you only pay once you've approved it. Want me to go ahead?

Joaquin
Web design for local businesses
45 Brunswick Place, London N1 6DX, UK

Not interested? Reply "no" and I won't email again.
```

## 9. Follow-ups (every run)
For each tracker row with Status "Messaged" or "Followed up":
- Gmail search `from:<their email>`. Any reply: set Status "Replied" and list it in the report (don't send anything; Joaquin answers replies himself).
- First check for bounces: `from:mailer-daemon <email>`. A bounce: note "EMAIL BOUNCED" and never email again.
- No reply, 3+ days since Date messaged, not yet followed up: send a reply **in the same thread** (Gmail `reply` with messageId = the latest sent message id from get_thread): "Hi, just checking you saw the preview I made: <URL>. Happy to change anything on it." Set Status "Followed up" and add "FU1 <date>" to Notes.
- 7+ days after FU1 with no reply: second follow-up: "When people search for <trade> in <city>, businesses with websites get the call. Yours is ready whenever you are: <URL>". Add "FU2 <date>".
- 7+ days after FU2 with no reply: final: "I'll stop emailing after this. The site's here if you ever want it: <URL>. All the best." Add "FU3 <date>", then never contact again.
- Any "no", "stop" or "unsubscribe" reply: set Status "Not interested" and never contact again.

## 10. Tracker
Claude Sheet "Website outreach tracker": artifact `16844044-0d95-4e66-881d-80c528a5d7a6`, workbook node `684debef-054b`, sheet `Leads`.
Columns: Business | Status | Phone | Type | Area | Rating | Reviews | Date messaged | Preview file | Notes.
Add new rows below the last filled row with Status "Messaged" and Date messaged = today once sent ("Not contacted" + "Draft only" if held back), Preview file = live URL, Notes = email address + "Sent <date>" + unknowns to confirm. Extend the Status dropdown to the new rows. (Rows 2-6 are old London leads; ignore them.)

## 11. Run report (SendUserMessage)
- The 5 businesses added (name, city, trade, rating, link)
- Emails sent and follow-ups sent; anything held back as a draft and why; replies received (highlight these)
- Problems: rejected candidates and why, missing data, search gaps, anything that failed (push, Pages, Gmail, tracker)
- Bounces found.

## What good sites in each trade have (checked against real sites, Nov 2026)
Fill what you can from real sources; ask the owner for the rest in the email ("What's missing").
- **Every site**: 3 short real Google review quotes (`quotes`, exact words, under 20 words each, labelled "Google review"; never invent or edit). Staff first names only if they appear in reviews (add as a "Good to know" line).
- **Barber / hair**: price and time per service (cut, fade, beard, kids, senior), walk-in vs appointment rule, barbers' names, photos of real cuts, payment methods. Ask for: price list, photos of cuts.
- **Cake / bakery**: sizes and how many each serves, flavors and fillings, how far ahead to order, deposit/payment, pickup/delivery, allergy note, and an order request form (`form`: name, phone, date, people, flavor, design). Ask for: sizes/servings and prices, lead time, deposit, cake photos.
- **Nail salon**: full menu with prices (manicure, gel, dip, acrylic full set/fill, pedicure tiers, add-ons like chrome, removal, kids), cancellation or walk-in policy, gift cards, techs' names. Ask for: price list, gift cards yes/no, photos of their work.
- **Restaurant / mariscos**: full menu with descriptions and prices, drinks, pickup/delivery or online order link, gift cards. Raw seafood/oysters/ceviche: add the consumer advisory `notice`. Ask for: menu with prices, food photos, ordering link.
- **Auto repair**: list of services (brakes, A/C, check engine, oil, transmission), makes served, warranty on repairs (e.g. months/miles), certifications (ASE) only if confirmed, waiting area/shuttle/after-hours drop-off, and a quote request form (`form`: name, phone, year/make/model, mileage, problem). Ask for: warranty, certifications, makes served, shop photos.
Optional JSON keys the builder supports: `quotes` [strings], `quotes_h`, `notice`, `form` {h, intro, subject, button, fields: [[label, text|tel|date|number|textarea]]}.
