# Casimir Pasa"buy" — project handoff

Pasabuy (personal shopping) run by Cath and her partner during their Bangkok trip, **Nov 13–20, 2026**.
They buy **Milk Love Whimsical House Fancon** merch at the booth on **Sun Nov 15** (Union Hall, Union Mall, Bangkok; they have fancon tickets)
and MuvMuv / MilkLove items from the **GMMTV Shop**, then ship to buyers in the Philippines.

## Live links
- Order website (public, for buyers): https://cathlauron.github.io/casimir-pasabuy/
- Order tracker (private, Google sign-in): https://cathlauron.github.io/casimir-pasabuy/tracker/
- Repo: https://github.com/cathlauron/casimir-pasabuy — GitHub Pages serves `main` / root. A push to `main` goes live in ~1–2 min (Pages build can sit in GitHub's queue for several minutes; an empty commit re-triggers it).

## Business rules (confirmed by Cath)
- Prices: baht × **₱1.92** (locked rate) × **1.12** (12% markup), rounded **up** to the whole peso. Only peso prices are shown — no baht, no rate, no "how prices are computed".
- Exceptions (flat prices, not the formula): **Collectible Random Card = ₱550** (`fixed:550`), **GMMTV Gasha Flip Acrylic Keychain = ₱475** (`fixed:475`, set Nov 10).
- **Full payment via GCash** (InstaPay QR on the page, account `AN*****A P.`). Buyers pay only **after** Cath confirms slots by DM.
- Order cut-off **Nov 14, 11:59 PM**. Refunds by **Nov 16**. Shipping in PH from **Nov 21**; buyer pays local shipping separately; **no meetups**.
- If sold out: buyer chooses **full refund** or **swap** for a GMMTV Shop item (pays the difference; if cheaper, the difference is refunded; if the backup is also gone, full refund). GMMTV Shop items are refund-only.
- Random items can't be chosen/exchanged. No cancellation after purchase.
- **Orders (Dec 31, 2026):** buyers tap **Place my order** → saved automatically (see "Place my order" section); they then DM only their order code. Old copy-paste message is the fallback if saving fails.
- Contact: IG / TikTok **@csmrzrzr**, X **@casimirpasabuy** (https://x.com/casimirpasabuy, created Dec 8, 2026; on the website in step 3, the FAQ, a "Copy & open X" button, and the `/links/` page — Cath's IG bio link page). Orders are captured only when the buyer DMs the order message.

## Slots (max quantities Cath can carry)
Fancon: random card 10 · transparent photo set 10 · Talkie doll 5 · card holder 5 · T-shirt 5 (shared across S–XXL) · acrylic display 5 · random doll keychain **single box only, 6** (whole 8-box set NOT offered) · headband 5 · journey bag 5 · phone strap 5 · GMMTV Gasha flip acrylic keychain 10 (one random capsule, ฿200, added Nov 10; `img/gasha.jpg` is a crop of the gasha poster with the baht heart painted out).
GMMTV Shop items: 5 each (33 items that were in stock on shop.gmm-tv.com/collections/muvmuv on Oct 30, 2026).

**Current status (Nov 14):** **all items are cut off** (`closed:true` on every FANCON item and on every SHOP item via the `.map`). To reopen one, remove its `closed:true` (shop items: take `closed:true` out of the `SHOP` `.map` and add it per item instead).

## Order website — `index.html` (single file + `img/`)
Static page, no backend. Edit the data block near `const FANCON = [` / `const SHOP = [`:
- Change slots: set `max:` on the item (the "N slots available" text uses it). `closed:true` = greyed out with "CUT OFF" tag and the + button disabled.
- Fixed price: `fixed: <pesos>`. Otherwise price = `Math.ceil(thb*1.92*1.12)` via `price(i)`.
- Leftover from the removed admin panel: `<script id="slots-state">` / `SLOTS` — harmless, `{}`; can be used for per-item overrides.
- Flow: pick items → details form (contact, PH address, courier) → per-item sold-out choice → GCash QR + account name/ref → "Last step: review & send" (summary + 2 agreement checkboxes) → **Review & send my order** (also the sticky bottom-bar button) → modal with order ID `CSB-XXXXX`, "Copy & open Instagram DM" (`https://ig.me/m/csmrzrzr`) / TikTok, "I've sent my order" tick.
- The copied order message format is what the tracker parses — **if you change it, update the tracker parser too.**
- Cath removed on purpose (don't re-add): baht prices, "rate locked" chip, "how prices are computed" and "are slots guaranteed" FAQs, "max N" labels, the old "Check out" button, the admin slot panel.
- Photos: fancon items are crops of the official poster or photos Cath supplied (`talkie`, `card`, `bag`, `tee`, `randoll`); `s_*.jpg` are GMMTV Shop product photos (600px). `avatar.png` = Cath's sticker (head + shoulders, circle). `gcash-qr.png` = payment QR.
- Mobile-first; test at 390px width.
- Stale-copy refresh (added Nov 10): TikTok/IG in-app browsers kept showing an old price after an update. At the end of the main script, the page fetches itself (`?check=`, `no-store`); if the live main `<script>` differs and the bag is empty, it reloads once to `?fresh=<time>`. Keep it the **last** inline `<script>` on the page, and never write a literal `</script>` inside it (split it as `'<\/script>'`) or the page breaks.
  The check only sees the main script, so a text/markup-only change (e.g. the Nov 14 "Orders are now closed" notice) would NOT reload old copies — **bump `PAGE_VERSION` (top of SETTINGS) on every publish.**

## Order tracker — `tracker/index.html`
Same UI as the earlier Claude-hosted tracker, now on **Firebase** (project `casimir-pasabuy`, Firestore collection `orders`, doc id = order ID).
- Google sign-in; admins: `catherine.lauron26@gmail.com`, `angelitapunzalan1999@gmail.com` (the `ADMINS` list in the module script only gates the UI — **Firestore Rules are the real protection**).
- Firestore Rules (set in the Firebase console):
  ```
  match /orders/{id} { allow read, write: if request.auth != null
    && request.auth.token.email_verified == true
    && request.auth.token.email in ['catherine.lauron26@gmail.com','angelitapunzalan1999@gmail.com']; }
  ```
- `cathlauron.github.io` must stay in Firebase Auth → Authorized domains.
- Paste-to-add: paste one **or several** buyer DM messages; `splitOrders()` splits on `CASIMIR PASA"BUY" ORDER CSB-`, `cleanPaste()` strips `[text](mailto:/tel:/https:)` link formatting, bullets `-`/`•`/etc. are accepted. Existing IDs → "Replace with pasted version" (keeps payment/refund/shipping fields).
- Per order: payment status/amount/GCash ref, booth purchase status, swap notes, refund due/status/ref, shipping fee/paid/status/tracking, notes. Marking Paid fills amount; marking Sold out sets refund Pending. Tabs: Orders, Buying list (paid vs unpaid quantities per item/size). Copy as CSV.
- The tracker page is unlinked from the order page and has `noindex`.
- **Profit tab** (added Nov 11, Cath's rule: profit counts **only items already bought**). Per order: `buyStatus` Bought = all items; Partially bought = the per-item counts in `boughtQty` (the "How many did you buy?" inputs); Not bought yet / Sold out / Cancelled = ₱0. Profit = order-message unit price − `THB[name]` × exchange rate (rate box, default 1.92, saved in localStorage per device), plus the order's `profitAdj` (for swaps). Shipping excluded. Also shows "not counted yet" profit from unbought items, and a "Profit so far" stat card.
- `THB` in the tracker is a copy of the order page's baht prices keyed by exact item name — **when you add or rename an item on the order page, update `THB` too**, or that item's cost shows as "?".

## Marketing assets — `tools/`
- `tools/poster/poster.html` — peso version of the official merch poster (`560f7764-image.png` base). Replaces baht hearts with peso hearts, covers the advance-purchase box with shop info + QR (`qr.png` → the website). Render with Playwright at 1080×1345, deviceScaleFactor 2. Needs `npm i @fontsource/fredoka @fontsource/nunito` in `tools/poster/`. The random card heart shows ₱550 (not yet marked cut off on the poster).
- `tools/video/rec.js` — Playwright script that films the order page frame-by-frame (9:16, 1080×1920, 30fps) with step captions and tap rings, then `ffmpeg -framerate 30 -i frames/%05d.jpg -vf crop=1080:1920:0:0,format=yuv420p -c:v libx264 -crf 20`. Paths inside are absolute from the original environment — adjust before running. `timing.txt` = caption timings for Cath's voiceover. Note: it adds the random card, which is now cut off — update the script before re-filming.
- TikTok hook direction Cath liked: highlight that **we built a website so buyers can order easily**.

## Working with Cath
- Show changes on a phone-width screenshot before publishing when the change is visual.
- Commit as `cathlauron`, then confirm the Pages build finished and the live page loads.

## Pricing update (Nov 30, 2026)
- Round-2 price = (baht × 1.12 + weight_g × shipping rate) × ₱1.92, rounded to the nearest ₱10.
- Shipping rate for **new items is ฿0.80/g** (`SHIP_PER_G`). Small GMMTV parcels cost ≈ ฿0.80/g (฿880 for 1,100 g); ฿0.50/g lost money on small carts.
- Items listed before Nov 30 carry `shipRate:0.5` so their prices stay the same. Don't add `shipRate` to new items.
- Pre-orders go in separate GMMTV checkouts from in-stock items (GMMTV ships a whole order on its latest date).
- **Customs (updated Dec 2):** Cath does NOT want customs fees counted in profit checks for GMMTV orders under ₱10,000 (≈ ฿5,200). Only warn her and factor in duties/taxes if a cart goes over ₱10,000 — e.g. no more than 2 DVD Boxsets per checkout.

## GMMTV Shop → Philippines shipping log (Cath asked to keep every real checkout figure)
Add each new checkout she shares. Use this table, not a per-gram guess, when checking a cart.
| Cart weight | Shipping |
|---|---|
| 400 g | ฿720 |
| 800 g | ฿720 |
| 1,100 g | ฿880 |
| 1,200 g | ฿880 |
| 1,300 g | ฿880 |
| 1,500 g | ฿880 |
| 1,700 g | ฿880 |
| 2,000 g | ฿880 |
| 2,250 g | ฿1,060 |
Pattern so far: up to ~1 kg = ฿720 · ~1–2 kg = ฿880 · above 2 kg = more (฿1,060 at 2.25 kg). Fill a cart up to 2 kg when possible.

## Dragon Courier (Thai forwarder) — quote received Dec 6, 2026
- Bangkok office (GMMTV can deliver here): 217/3 Crystal Garden Bldg., 3rd floor, Sukhumvit Soi 4, Klongtoey, Bangkok 10110. Account is under **Angelita Punzalan** (Cath's partner). GMMTV checkout: recipient **Angel EP5S2U8** (confirmed by Dragon on LINE Dec 6, 9:25 pm), phone **02 656 9020** (confirmed by Dragon on LINE Dec 6), their office address. They repack into a smaller box for free.
- Contact: LINE "Dragon Courier", FB "Dragon Courier Service Thailand", +66 65 937 0812, WhatsApp +66 97 919 0199, info@dragoncourier.com. 30+ yrs, family owned.
- Express air, **duties & taxes included** (nothing to pay in PH), door-to-door with tracking, no min/max weight, optional insurance.
- Cavite = Luzon zone 31-C, 2–6 working days (J&T/GO21). Pick-up option at GO21, Lot 3-C Victoria Park, Manila Doctors Village, Almanza Uno, Las Piñas (Mon–Sat 9–18, bring photo ID) — cheaper.
- Rates in THB (assumed baht, confirm) — Luzon / Pick up:
  0.5 kg 349/338 · 1 kg 457/416 · 1.5 kg 530/494 · 2 kg 612/571 · 2.5 kg 711/665 · 3 kg 809/758 · 3.5 kg 935/851 · 4 kg 1,033/944 · 5 kg 1,242/1,131 · 6 kg 1,450/1,317 · 8 kg 1,868/1,690 · 10 kg 2,285/2,063 · 15 kg 3,329/2,996 · 20 kg 4,372/3,928 · 30 kg 6,459/5,793. 31–70 kg: 213/165 per kg.
- Add ≈ ฿50 GMMTV domestic delivery to their office. Vs GMMTV direct: 1 kg ฿507 vs ฿720; 2 kg ฿662 vs ฿880; 4 kg ฿1,083 vs ~฿1,760.
- Confirmed Dec 6: prices are in **THB**. Payment: cash, bank transfer (Krung Thai Bank, Dragon Courier Co., Ltd. — details in their LINE), Thai QR / PromptPay, or **Wise** (easiest from PH). Pay **after** parcels reach their office and they confirm the final cost, **before** export. Charged by actual or volumetric weight, whichever is higher (bulky light items like plushies/hats may cost more). Insurance = 2% of insured value.
- Quote Dec 6 for the Jewel box + headband + Polcasan Sitting Buddy + hat cart (≈1.2 kg): ฿530 to Cavite, more if volume weight is higher.
- **GMMTV checkout checklist when shipping via Dragon (Cath asked to keep this, Dec 6):**
  1. Recipient: **Angel EP5S2U8** (confirmed Dec 6) · Address: **217/3 Crystal Garden Bldg., 3rd floor, Sukhumvit Soi 4, Klongtoey, Bangkok 10110** · Phone: **02 656 9020** (confirmed Dec 6).
  2. Before paying, check the Thai domestic shipping fee in the cart. If it's much more than ~฿100, stop and re-compare with GMMTV direct.
  3. After placing the order, send the GMMTV order number **and the Thai tracking number** to Dragon Courier (LINE) so they can follow up.
  - Dragon (LINE, Dec 6): mark the package and delivery label with your name + EP5S2U8. **Phone: use 02 656 9020** (they confirmed; 9019 was a conflicting number). **Label name: "Angel EP5S2U8"** (confirmed Dec 6, 9:25 pm).
- **First Dragon test order placed Dec 7, 2026:** GMMTV order **#3442111** (paid, 19:22 Thai time) → Angel EP5S2U8 at Dragon's office. Items: Jewel Random Doll Keychain ×2, Jewel Headband ×1, Polcasan (MuvMuv) Sitting Buddy ×1, Polcasan (MuvMuv) Fluffy Ear Pop Hat ×1. Subtotal ฿3,180, **Thai shipping ฿0** (free domestic delivery to Dragon on this order), total ฿3,180. Next: send order number + tracking to Dragon, wait for arrival photos + final cost, pay to the Krung Thai account, export Mon/Wed/Thu/Sat.
  - What's in #3442111: Jewel Random Doll ×1 for CSB-8VGWA (Angela) + Jewel Headband for CSB-QY8FA (Rizza) — both marked Bought in the tracker Dec 7; **1 extra Jewel Random Doll (stock)** → listed on the website, JanJingJing tab, id `jj_randoll_oh`, ship group `transit2` ("arriving around 3rd week of December"), ₱1,070, 1 slot; **Polcasan Sitting Buddy + Fluffy Ear Pop Hat = personal (for Cath & Bebi), not for sale, not counted in profit.** When Dragon bills, split the shipping: only the buyer/stock share is a business cost.
  - Backup Excel updated: Casimir-Pasabuy-Buyers-Backup-2026-12-07.xlsx (new "Stock & Personal" tab).
- **Questions to ask Dragon Courier (Bebi asked to keep this list, Dec 6). Answers from LINE Dec 6, 9:29 pm marked ✅; ⏳ = their team replies Mon Dec 7:**
  1. ✅ (Dec 7) They combine parcels from different shops **only if all arrive the same day**. Parcels arriving on different days → **storage fee ฿50 per day**.
  2. ✅ Storage: **฿50/day** (see 1). Combining 2 × 1 kg (฿914) into 2 kg (฿612) saves ≈ ฿300 = ~6 days of storage, so holding a parcel a few days can still pay off; otherwise ship on the next export day.
  3. ✅ They send **photos on LINE whenever they receive your items**.
  4. ✅ Box worth over ₱10,000: **still duty & tax included for Cavite — no separate customs bill to the receiver.**
  5. ⏳ Lost/damaged claim process, how long, how much paid back.
  6. ✅ Insurance: **optional**, 2% of the insured value you choose. **Covers LOSS of the box only — not damage, not delay.** Insured value has limits; they "can't promise a full-value payout". → Damage risk is ours (same as Lily House): pack well, tell buyers.
  7. ✅ Volume weight (kg) = **L × W × H (cm) ÷ 5,000**; charged on whichever is higher, actual or volume. E.g. 30×20×15 cm box = 1.8 kg even if it weighs 1 kg.
  8. ✅ (Dec 7) Yes, parcels from different shops can be combined (same-day arrival rule / ฿50/day storage). Can other Thai shops (Lily House, Jayna, Bint, Jane Yeh) send to "Angel EP5S2U8" and be combined with GMMTV parcels?
  9. ✅ Repack at their office **free** if needed. ⏳ Photos of contents before export / removing shops' outer boxes.
  10. ✅ They charge in **Thai baht only**; Wise converts when you pay. ✅ (Dec 7) For Wise / international transfer **the sender pays all bank costs (local + international)** so they receive the full baht amount. Payment options (Dec 7): Thai bank transfer — **official account confirmed Dec 7: Krung Thai Bank, account name "Dragon Courier Co., Ltd.", Nana Nua branch, SWIFT KRTHTHBK** (number on their "Payment Details" image in LINE; a Kasikorn account they sent first was a mistake — don't use it). Their card says "Pay in advance"; finance contact financial@dragoncourier.com, cash at the Bangkok office, Wise / international transfer, or PH remittance service J&L (independent of Dragon; details in their LINE).
  11. ✅ PH export days: usually **Mon, Wed, Thu, Sat**. Parcels must reach their office **at least 1 day before** export.
  12. ⏳ Split one shipment to several PH addresses? Cost per extra address?
  13. ✅ **You can write the real purchase value on the Dragon airway bill.** Don't put value info or paperwork (receipts) inside the box. ⏳ Seeing the declaration before export.

## Lily House (Thai GL novels, English translations) — answers received Dec 6, 2026 (LINE)
- Shipping to PH direct: computed at checkout by weight (add to cart + enter address to see). 7–14 working days, with tracking. Their guide: import duties/taxes are the **buyer's** responsibility, not in the checkout price (refused parcel = destroyed, no refund).
- Can deliver to **any Bangkok address** (e.g. Dragon Courier's office) — fill the address in yourself; **Thai phone number required** (use Dragon's 02 656 9020).
- In-stock + pre-order in one order = **shipped together when all books are ready** → put pre-orders in a separate order (same rule as GMMTV).
- Pre-orders: 7–14 days for restocked titles, ~30 days for new releases (guide: production 2–4 weeks after the pre-order period ends; [PRE] tag on pre-order items).
- Payment: credit card on the website (overseas orders OK); wire transfer if no card; orders held 24 h.
- Refunds (https://lily-house.com/international-shipping-guide-2/): **no refund for damaged items** — only wrong items get a full refund. Sold-out case not stated. → Damage risk is ours: tell buyers before they order, and ask Dragon to pack books well.
- More answers (LINE, Dec 8): sold-out books **can't be ordered at all** (so no sold-out refunds to handle once an order goes through). Delivery within Bangkok (e.g. to Dragon's office) **1–3 days, from ฿50** (exact fee shows in the cart). Every order, domestic and international, is packed with **bubble wrap in a sturdy box**. **No discount for 10+ books**; wholesale has a minimum order value and goes through their sales team.
- Next: compare Lily House direct-to-PH shipping (check a 1–2 kg cart at checkout) vs Lily House → Dragon office (≈free/cheap Thai delivery) + Dragon rate.

## Growth limits (agreed with Cath, Dec 6, 2026) — remind her when a round goes over
1. **Money:** only hold as much prepaid buyer money (unshipped orders) as she could refund from her own pocket if a parcel is lost or items sell out. Raise as savings grow.
2. **Orders per round:** ~15–20 buyers until the first Dragon Courier test shipment arrives; 30–40 after 1–2 successful Dragon shipments (then send bigger combined 5–10 kg shipments).
3. **Slots per item:** 5 by default; 10 only for fast sellers (Random Doll Keychains, DVD Boxsets).
4. **Pre-orders:** cap at ~3 months wait (Feb 2027 items like Jane Yeh's KOKO are at the edge).
5. **New sources:** add one shop at a time (test Lily House books first, then Jayna / Bint / Jane Yeh).
6. **Time:** fixed pasabuy days (e.g. weekly checkouts, set update days) because of her night shift.
7. **Price floor:** never below cost + shipping (e.g. DVD Boxset ≈ ₱5,050 via GMMTV direct).
8. **When it's regular income:** look into DTI business name + BIR registration (not legal advice; she should check requirements).

## Buyer order page — `my-order/` (added Dec 14, 2026)
- Public page `https://cathlauron.github.io/casimir-pasabuy/my-order/` (noindex). Buyer enters order ID + 6-char PIN, or opens the magic link `my-order/#CSB-XXXXX-PIN` (the part after # never leaves the phone). Remembers up to 6 orders on the device (localStorage `csb-my`).
- Shows: status hero, 8-step journey (Order received → Paid → Bought → On the way to us → Arrived at our place → Packed → Shipped → Delivered), per-item stage chips, payments/refund/shipping fee (GCash QR modal), courier + tracking (copy), note from us, DM buttons that copy a message with the order ID. No address, phone, GCash name/ref, private notes or profit.
- Data: Firestore collection `track`, doc id = SHA-256 of `OID|PIN`, one field `data` = JSON string from `publicView()` in the tracker. Read with the Firestore REST API (no SDK).
- Tracker: each order has `pin`, `itemStage[]` (Waiting to buy / Pre-order placed / Bought / On the way to us / Arrived at our place / Sold out) and `buyerNote`. Every save re-publishes the buyer page. Buttons: Create buyer page + PIN, Copy message for buyer, Copy link, Preview, New PIN (old link stops working), and "🔗 Buyer pages for all orders" (top).
- Firestore Rules needed (Cath/Bebi paste in the Firebase console):
  ```
  rules_version = '2';
  service cloud.firestore {
    match /databases/{database}/documents {
      function isAdmin() { return request.auth != null && request.auth.token.email_verified == true
        && request.auth.token.email in ['catherine.lauron26@gmail.com','angelitapunzalan1999@gmail.com']; }
      match /orders/{id} { allow read, write: if isAdmin(); }
      match /track/{id} { allow get: if true; allow list: if false; allow write: if isAdmin(); }
    }
  }
  ```

## Reviews (added Dec 14, 2026)
- Website: "⭐ Reviews" tab (`#reviews` link opens it). Reads public collection `reviews` via REST: average, star bars, tag counts, star filter, "✓ Verified buyer", items bought, our reply.
- Buyers post from `my-order/` ("Rate your order", shown once shipStatus is Shipped/Delivered): 1–5 stars, tags, text ≤1000, optional first name. Writes to `reviewInbox/{trackHash}` (one review per order; create-only, rules check the track doc exists).
- Tracker "⭐ Reviews" tab: Publish (copies to `reviews` with a random id so the track hash stays private), reply, hide, delete. Order panel has "⭐ Copy review request" once shipped.
- Rules add: `reviewInbox` (get: public · list/update/delete: admin · create: validated, status 'pending') and `reviews` (read: public · write: admin). Full rules text in the Firebase console.

## Hero + one link for everything (Dec 14, 2026)
- Hero (Cath picked, Dec 14): "Official GL merch, from your faves to your doorstep" (no single fancon names in the headline). Chips: 📦 Track my order (#order), ⭐ Buyer reviews (#reviews).
- "Open now" banner (`#opennow`) is built from item cutoffs and hides groups whose cutoff has passed (groups list `G` near `openReviewsFromHash`). Add new groups there when adding items with a cutoff.
- "📦 My order" tab embeds `my-order/?embed=1` in an iframe (auto-height). Buyer links are now `https://cathlauron.github.io/casimir-pasabuy/#CSB-XXXXX-PIN` (tracker `BUYER_URL`); old `my-order/#…` links still work.
- Transit text no longer promises dates; `jj_randoll_oh` shows "Already bought" (not "On the way") until Dragon ships it.

## Dec 15, 2026 — kept on the public site (Bebi confirmed)
- Bebi briefly asked to remove Reviews + My order (Dec 15, ~midnight), then clarified the tabs **should be on the official website**. They were restored the same night. The private tracker keeps the Buyer page box, PIN buttons and Reviews inbox (needed to run them; the tracker itself stays admin-only).
- The tab row sits on its own line under "Choose your items" (`.shop-sec .sec-head` column layout) so it never jumps when the tab note length changes. Tab notes list only deadlines that are still open.

## Order status by code (Dec 15, 2026 — Bebi's design)
- Website "📦 My order" tab: buyer types only the order code (CSB-XXXXX) → sees each item with 6 steps: Order placed → Bought → On the way to PH → Preparing in PH → PH to customer → Delivered (or "Sold out · refunded"). Nothing else (no money, tracking, names). Link form: `…/casimir-pasabuy/#CSB-XXXXX`.
- Data: public Firestore `status/{OID}` with one field `data` = JSON of `statusView()` in the tracker (item name, qty, step, flag). Every tracker save updates it; "🔗 Update all order statuses" refreshes all.
- Step mapping: item stage Waiting to buy → 0, Bought/Pre-order placed → 1, On the way to us → 2, Arrived at our place → 3; order shipStatus Packed → 3, Shipped → 4, Delivered → 5.
- PIN pages (`my-order/`, `#CSB-XXXXX-PIN`) still exist for the review form.
- Rules add: `match /status/{id} { allow get: if true; allow list: if false; allow write: if isAdmin(); }`

## Review box with photos (Dec 15, 2026)
- Website ⭐ Reviews tab has "✍️ Write a review": order code + stars + tags + text + up to 3 photos (shrunk in the browser to ≤900 px JPEG, ~≤240 KB each, stored as data URLs in the doc — free, no Firebase Storage) + optional name.
- Writes `reviewInbox/{OID}` (one per order code; rules check `status/{OID}` exists). Tracker ⭐ Reviews shows photos; Publish copies them to `reviews`.
- Tracker publishes every order's `status` automatically once each time it's opened (no button needed).

## GMMTV order #3431997 (Nov 30, shipped; on the way to PH as of Dec 15)
- MuvMuv Random Doll ×3 (CSB-8VGWA, CSB-E57GT + **1 extra stock**), Jewel Journey Bag (CSB-8J4FS), Baby MuvMuv Rubber Bag Tag (CSB-5PUWF), Moonshadow: The Afterglow Collectible Card Set ×1 (extra stock). Subtotal ฿3,420 + shipping ฿880.
- Tracker item stages for those buyers set to "On the way to us" Dec 15.
- Extras to sell (Bebi, Dec 15): MuvMuv Random Doll (`randoll_oh`, MilkLove tab), Jewel Random Doll (`jj_randoll_oh`, JanJingJing tab, now 'On the way'), Moonshadow card set (`moonshadow`, moved to the EmiBonnie tab). 1 slot each, all show "On the way to us".

## GMMTV stock check (Dec 16, 2026)
- NamtanFilm Lunar Fluffy Ear Pop Hat (`nf_earhat`) sold out at GMMTV → marked sold out on the website (no buyer had ordered it).
- Still OK: ANY Ear Pop Hat, ANY Love Session tee (S sold out; M–XXL in stock), Lunar Random Doll whole set, all 3 GL DVD Boxsets (pre-order open).
- How to check: open each collection page in the built-in browser; a card with an `img[alt="Sold Out"]` badge = sold out, a span = IN STOCK / PRE-ORDER / PRE-ORDER CLOSE. JJ DVD is only in /categories/preorder, not /collections/jewel.

## BL merch (Dec 16, 2026) — BL tab grouped by couple (`grp` field → `.grp-h` headings)
- LukeMick · Good Boy Series: Collectible Card Set ₱940, Flowerbloom Bandana ₱920 (in stock), RuthJi Photo Strip Keychain ₱670 (pre-order, ship group I = late Jan 2027). Order until Dec 26.
- WilliamEst: Wesley Card Holder + photocard ₱920 (pre-order, closes **Dec 20** — GMMTV closes Dec 21), Wesley Rubber Phone Strap ₱600 (in stock, until Dec 26).
- **Dragon pricing:** these use `shipRate:0.5` = (baht × 1.12 + g × ฿0.50) × ₱1.92 (Dragon ≈ ฿507/kg incl. ฿50 Thai delivery). Keep Dragon boxes ≥ 1 kg.
- Photos: `img/bl_*.jpg`, captured from GMMTV product pages in the built-in browser (logo cropped). The container cannot reach cdn.gmm-tv.com.
- Posters must not show real people, so the X poster (`X-Casimir-BL-Merch.jpg`) uses icons for the card set and RuthJi keychain.

## Dragon: no perfume (LINE, Dec 16, 2026)
- Dragon Courier **cannot ship perfume**, including 30 ml bottles. So MILLFOIS (Love's perfume brand, At The Clockwise, **16 ml** bottles, ฿1,190 each on LINE Shopping @millfois) is **not listed**. MILLFOIS (LINE, Dec 16): delivers anywhere in Thailand incl. Sukhumvit Soi 4, but **no international shipping to PH**. Only option: hand-carry on a trip (16 ml fits the 100 ml cabin-liquids rule).
- Dec 16: the extra MuvMuv Random Doll (`randoll_oh`) was bought by CSB-E93AU (paid ₱1,070) → marked sold out on the website; tracker stage set to "On the way to us" (same parcel #3431997).

## Dec 17, 2026 — JimmySea check + stock
- Good Boy Collectible Card Set (`bl_gb_cards`) now OUT OF STOCK at GMMTV → marked sold out (no buyer had ordered it).
- JimmySea **I Will Always Save You** (series starts Dec 19, GMM25): GMMTV has only the **novel (Thai version)**, ฿390, 400 g, 354 pages, bonus postcard + bookmark, `/product/i-will-always-save-you-novel-thai-version-th`, **stock_qty 1** on Dec 17. No photocard set yet. Dragon price ≈ ₱1,220.
- Tip: the product page calls `POST /api/product-info`; its response has `weight` (g), `stock_qty`, `unitprice`. Read it with the built-in browser network tool to price items with real weights.

## GMMTV stock check (Dec 20, 2026) — no website change needed
- All listed items still available: Wesley card holder + RuthJi keychain + 3 GL DVD boxsets (pre-order open), Good Boy bandana, Wesley phone strap, ANY ear pop hat, ANY Love Session tee (S sold out; M–XXL in stock), Lunar random doll whole set, Ticket to Heaven novel 2nd ed. (English) — all IN STOCK.
- Collection pages that work: /collections/emi-thasorn, film-rachanun, est-supha, good-boy-series, ticket-to-heaven, /categories/preorder.

## GMMTV order check (Dec 20, 2026)
- GMMTV order tracker: shop.gmm-tv.com/trackorder → order no. + last 4 digits of the **account** phone (not the delivery phone; the Dragon office number is rejected). Order emails go to catherine.lauron26@gmail.com.
- #3431997 (direct to PH, EMS CP081549444TH): shipped Dec 11 → Hong Kong Dec 13 → arrived Manila Dec 18, **in PH customs**. Tracker stages stay "On the way to us".
- #3442111 (to Dragon): GMMTV status still **paid, not shipped** on Dec 20. Fixed: CSB-8VGWA Jewel doll + CSB-QY8FA Jewel Headband stage back to "Bought"; website `jj_randoll_oh` back to `transit2` "Already bought".
- **#3456906** (placed Dec 13, to Dragon, ฿590): MuvMuv Bubble Puff Doll Keychain pre-order for CSB-5PUWF (Bettina) — ships from early April 2027. Tracker stage set to "Pre-order placed".
- Thai Post EMS tracking works in the built-in browser: track.thailandpost.co.th/?trackNumber=…
- Dec 20 fix: in a *Partially bought* order, an item with bought qty 0 now shows "Sold out · refunded" to buyers when the order has a refund or is shipped/delivered (was "Order placed" for refunded random cards).

## Poster archive (Dec 21, 2026 — Bebi asked)
- Every **approved** poster goes into Google Drive folder **"Casimir Pasabuy Posters"** (id `1duBU8dsW_0EGNyP4HL-Ixpc3zAoIE9OK`, owner catherine.lauron26@gmail.com). Name files `YYYY-MM-DD <name>.jpg`. Upload with the Google Drive connector (create_file, parentId = folder id). Only finals she approved, not draft options.
- 51 posters (Nov 29 – Dec 21) uploaded Dec 21. Folder shared with Bebi (angelitapunzalan1999@gmail.com) as **editor** — she sees it under "Shared with me"; storage stays in Cath's Drive (Bebi chose this, Dec 21).

## Blush Blossom DVD Boxset (added Dec 23, 2026)
- `bb_dvd` on the MilkLove tab: Blush Blossom Fan Fest 2026: Midnight Bloom DVD Boxset, ฿2,190, **fixed ₱5,900** (Bebi's price), 5 slots, In stock (ship A), **no deadline** (Bebi, Dec 23: GMMTV gave none) — `nocutoff:true` keeps it open past the fancon tab's default cutoff; banner + tab note say "while stocks last". **Ship through Dragon Courier.** Bebi (Dec 23): **we check out once 5 orders are in** (on the item text + posters).
- GMMTV page: /product/dvd-boxset-blush-blossom-fan-fest-2026-midnight-bloom-th. Real weight **1,000 g** (from /api/product-category, Dec 23) → Dragon 1 kg ฿457 + ~฿50 Thai delivery = cost ≈ ₱5,178, profit ≈ ₱722/box at ₱5,900.
- Photo `img/bb_dvd.jpg` = crop of the GMMTV product image (logo cropped). Tracker `THB` has the name.

## GMMTV catalogue check (Dec 23, 2026) — how to list everything with weights
- In the built-in browser on shop.gmm-tv.com, `fetch('/api/product-category',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({url_path:'<category>'})})` returns every product in that category (no token needed): name, unitprice, **weight (g)**, sell_type_id (1 in stock, 3 pre-order), date_close, estimate_shipdate, url_path. Categories come from GET /api/category (boxset, keychain, bag, accessories, apparel, photocard, preorder, others…). `stock_status_id` 2 = available, 1 = sold out. `stock_qty` is always 1 (a flag, not a count).
- Dec 23 findings: new GL items not on our site — Magnetic Mirror Wallets ฿490/250 g (MuvMuv, Lunar, ANY, Jewel, Vimmy, Polcasan), Spinner Magnetic Grips ฿290/200 g (MuvMuv, ANY, Jewel, Vimmy, Polcasan), Polcasan Bubble Puff ฿590 (in stock), Blush Blossom fan fest tees ฿750/400 g (MuvMuv, Lunar, ANY, Vimmy), Blush Blossom Tiny Sticker ฿250, Fandom Character Calendar 2027 ฿590/400 g, denim totes ฿450/฿690. Back in stock / still in stock but CUT OFF on our site: MilkLove + NamtanFilm acrylic display sets (re-listed Dec 23), MuvMuv / Jewel / Lunar headband, journey bag, random doll single + whole set, transparent photo sets, MuvMuv card holder, Jewel + Lunar phone straps.

## Reopened Dec 23, 2026 (Bebi) — photocard items, no deadline
- `tps` (MilkLove TPS ₱940), `nf_tps` (₱980), `jj_tps` (₱980), `holder` (MuvMuv Card Holder ₱990): `nocutoff:true` → open while stocks last (all in stock on GMMTV Dec 23). Same prices as before. Banner group + tab notes updated.

## 📸 Photocards tab (added Dec 23, 2026 — Bebi)
- New tab `pc`: list `PCS` (20 in-stock GMMTV photocard sets, 5 slots each, `cutoff` **Jan 10, 2027 11:59 PM**, ship A, `shipRate:0.5` Dragon pricing: Hotshot ₱1,110, OffGun Elements ₱1,210) + `PC_GROUPS` (headings by couple, "BL · Hotshot Series team" for the 14 single-set couples). Moonshadow (`moonshadow`, EmiBonnie tab) is also shown here (same object, slots stay in sync). Bebi removed non-photocard items (transparent photo sets, card holder) from this tab.
- Layout **C = swipe rows per couple** (Bebi's pick); `?pclayout=A|B` previews compact grid / list rows. Cards show `label` (couple) + `sub` (series).
- Photos `img/pc_*.jpg`: screenshots of GMMTV product images via the built-in browser (`/_next/image?url=https://cdn.gmm-tv.com/product/<img_primary>`), GMMTV logo cropped. Tracker `THB` has all 20 names (฿450).
- Bebi (Dec 23): check out every 2 weeks-ish — GMMTV checkouts for these around Jan 6 and at the Jan 10 close (confirm with her).
- Profit check (Dec 23): Hotshot-type PC sets ≈ ₱102 each, OffGun ≈ ₱106 (at Dragon ≈ ฿0.50/g, i.e. boxes ≥ 1 kg); Blush Blossom DVD ≈ ₱722. Bebi kept ₱1,110 for now. A PC set shipped alone in a small Dragon box loses money → only check out PC sets in a ≥ 1 kg Dragon box (with the DVD or 6+ sets).

## GMMTV stock check (Dec 26, 2026)
- **Blush Blossom DVD Boxset (`bb_dvd`) SOLD OUT at GMMTV** (stock_status_id 1 in boxset, milk-pansa and emi-thasorn) → marked `soldout:true, closed:true`, meta "Sold out at the official shop"; removed from the MilkLove tab note (banner hides it automatically).
- Everything else open is still available: MilkLove + NamtanFilm DVDs (pre-order close Dec 28), JJ DVD (Jan 4), MilkLove/NamtanFilm/JJ transparent photo sets, MuvMuv card holder, ANY Love Session tee + ANY ear pop hat (only in /api/product-collection `emi-thasorn`, not in categories), Lunar random doll whole set, all 20 photocard sets, Good Boy bandana, RuthJi keychain (GMMTV closes Dec 28), Wesley rubber strap, Ticket to Heaven novel 2nd ed (English), Moonshadow card set.
- Tip: `POST /api/product-collection {url_path:'<collection>'}` lists a collection (e.g. emi-thasorn, film-rachanun, muvmuv, jewel, milk-pansa) — some items are missing from the category lists.

## 🎹 The Love of Siam tab (added Dec 26, 2026 — Bebi)
- 13 items from GMMTV's "The Love of Siam The Musical" merch (GeminiFourth), list `LOS`, tab `los` (between EmiBonnie and BL), 5 slots each, Dragon pricing (`shipRate:0.5`, real API weights). In-stock items `nocutoff:true` ("open while stocks last"); **ANY Bear Doll** (`los_bear`, ₱3,140) is a pre-order, `cutoff` Jan 10 2027, ship group **J** = "ships early May 2027" (GMMTV closes Jan 11; ships early May — over our ~3-month pre-order limit, Bebi OK'd it because ANY fans will wait). Look Khunnoo random doll = sold out at GMMTV, not listed.
- Dec 26: Collectible Random Card hidden from the website (sells out fast; Bebi). Removed from the poster too.
- Prices: tee ₱1,870 (S–XXL), hoodie ₱3,040 (no size picker yet — GMMTV lists no sizes), June Bag ₱3,160, Mew Cap ₱1,340, Tong backpack ₱1,470, Gemini/Fourth necklace ₱1,290, mini photo set ₱1,060, rubber doll keychain ₱1,160, notebook ₱1,220, program book ₱1,140, random card ₱530.
- Photos `img/los_*.jpg` (GMMTV product images via the built-in browser, logo painted out). Tracker `THB` has all 13 names.
- Direct link for fans: `https://cathlauron.github.io/casimir-pasabuy/#loveofsiam` (hash handler also accepts #fancon #namtan #jj #eb #bl #pc). Tab row now scrolls the chosen tab into view.
- Poster: `LoveOfSiam-Casimir-Prices.jpg` = official poster with peso prices, our QR (top-left), brand chip (top-right), "ORDER NOW WITH US!" / "PRE-ORDER NOW!" banners (GMMTV wording covered), Look Khunnoo prices → "SOLD OUT".

## Back in stock (Dec 26, 2026 — Bebi)
- Reopened 15 items that GMMTV has back in stock, `nocutoff:true` + tag "Back in stock", while stocks last, same prices/slots: MuvMuv `randoll`, `randoll_set`, `bag`, `headband`, `acrylic`; Lunar `nf_randoll`, `nf_bag`, `nf_headband`, `nf_strap`, `nf_acrylic`; Jewel `jj_randoll`, `jj_randoll_set`, `jj_bag`, `jj_headband`, `jj_strap`. Both acrylic sets moved from ship B (pre-order) to A (in stock). New "Back in stock" group in the banner list `G`; tab notes updated. MuvMuv phone strap is NOT back (sold out at GMMTV).
- Poster `2026-12-26 Back In Stock.jpg` (Drive posters folder): mix of the "MuvMuv Last Pieces" style (cream dots, polaroids, MuvMuv sticker) + "PC Sets" receipt. Character items only, no real people.
- GMMTV `/api/category` now returns "Unauthorized"; use the category names (boxset, keychain, bag, accessories, apparel, photocard, preorder, others, stationery) and collections directly. `/api/product-category` returns a bare array.

## GMMTV #3442111 arrived at Dragon (Dec 26, 2026) — for the Monday Dec 28 buyer update
- Dragon sent arrival photos on LINE Dec 26, 5:54 pm: EMS box 0.904 kg, contents bubble-wrapped. They asked for item details/quantities + receiver's full address (Bebi replying). Next: Dragon's final cost → pay (Krung Thai / Wise) → export (Mon/Wed/Thu/Sat).
- Monday update (Bebi): tell **CSB-8VGWA (Angela)** (Jewel Random Doll) and **CSB-QY8FA (Rizza)** (Jewel Headband) that GMMTV has shipped their items and they're on the way to PH via our forwarder. Set their tracker stage to "On the way to us". Extra stock Jewel doll `jj_randoll_oh` is in the same box (can switch to "On the way").
- #3431997 (EMS CP081549444TH, PHLPost tracking.phlpost.gov.ph, Bebi's screenshot Dec 26): Dec 18 received in PH → sent to customs; **Dec 21 "Handed over to customs authority for final delivery"**. Waiting for delivery to us. Buyers told (Dec 26): CSB-8VGWA, CSB-E57GT, CSB-E93AU (MuvMuv Random Doll), CSB-8J4FS (Jewel Journey Bag), CSB-5PUWF (Baby MuvMuv Bag Tag).

## Dec 26, 2026 — parcels update (Bebi)
- #3442111 (Dragon, 0.904 kg) reached Dragon's office Dec 26 and is going to PH → tracker: CSB-QY8FA Jewel Headband + CSB-8VGWA Jewel Random Doll set to "On the way to us"; website `jj_randoll_oh` back to `transit` "On the way". Dragon asked for item list + receiver address on LINE.
- #3431997 (EMS, first batch) released by PH customs, on its way to us (tracker stages already "On the way to us").
- Bettina CSB-5PUWF MilkLove DVD still "Waiting to buy" — GMMTV pre-order closes Dec 28.

## 💌 My Baby Girl tab (added Dec 26, 2026 — Bebi)
- New source: LINE shop **mybabygirl.club** (https://shop.line.me/@mybabygirl.club, "My Baby Girl Club" apparel, free size, model 167 cm). Tab `mbg`, list `MBG`, 5 in-stock items, 5 slots each, ship A, `shipRate:0.5`, **orders until Jan 17, 2027** (Bebi): Long Sleeve Dark Grey / Baby Blue / White ฿930 → ₱2,290 (profit ≈ ₱216), Wassup Baby Girl Tee Grey / Cream ฿850 → ₱2,070 (≈ ₱198). Weights are guesses (300 g / 250 g) — the shop lists none. Shop must deliver to Dragon's office (ask seller on LINE; Thai delivery fee not in the price).
- Photos `img/mbg_*.jpg` = product-only shots from the LINE shop gallery (no model photos). Link: `#mybabygirl`. Tracker THB updated.
- Poster "What's up baby girl?" (Starter Pack style), 4 colour versions in /home/claude/poster/mbg.

## Dec 26, 2026 (evening) — MilkLove Acrylic Photo Display Set sold out
- GMMTV Shop posted SOLD OUT (X, Dec 26, 8:14 pm) for the MilkLove Acrylic Photo Display Set (and the Fandom Character Calendar 2027, not on our site). `acrylic` → `soldout:true, closed:true`, "Sold out at the official shop"; removed from the MilkLove tab note. NamtanFilm `nf_acrylic` unchanged (not in the post).

## GMMTV stock check (Dec 27, 2026) — no website change needed
- All 62 open GMMTV items still available, prices unchanged: MilkLove + NamtanFilm DVDs (pre-order closes Dec 28 on GMMTV, ours Dec 27), JJ DVD (Jan 4), all 3 transparent photo sets, MuvMuv card holder, the 15 back-in-stock items, NamtanFilm acrylic set, ANY tee + ear hat, all 20 photocard sets, Ticket to Heaven novel 2nd ed (English), all 12 Love of Siam items (ANY Bear Doll pre-order closes Jan 11). My Baby Girl (LINE shop) not checked.
- API note: `/api/product-category` and `/api/product-collection` now return 403 "Failed to retrieve token" until a shop page has loaded (it calls `POST /api/token2`). Open e.g. /categories/photocard first, then fetch. `/api/collection-list` (POST `{}`) lists every collection; `GET /api/category` works after the token too. Loop all categories + collections in one script but expect it to run >45 s (wait for it).
- Still in stock but cut off on our site: Baby MuvMuv Rubber Bag Tag (`bagtag`, ฿390, 200 g), Polcasan Bubble Puff (฿590).
- New, not on our site: ViewMim Mesmerizing (150 g) + Elements of Seasons (250 g) photocard sets ฿450 (all MilkLove/NamtanFilm/JJ/EmiBonnie PC sets sold out); The Love of Siam The Musical Collection Boxset ฿2,790 / 1,000 g, pre-order until Jan 25, ships ~Apr 15; World of Wonders (GMMTV fandom characters photobook) ฿990 / 600 g, pre-order until Jan 25, ships ~Jan 30; I Will Always Save You collectible card set ฿390 / 100 g, pre-order until Jan 4; Kiss Me, Remember? collectible card set ฿390 / 100 g, in stock; MOONSHADOW perfume ฿990 (Dragon can't ship perfume).

## GMMTV #3485655 (Dec 27, 2026) — Bettina's MilkLove DVD
- Placed + paid Dec 27, 18:50 → Angel EP5S2U8 at Dragon's office. DVD Boxset Milk Love Whimsical House Fancon ×1, ฿2,190 (pre-order) for **CSB-5PUWF (Bettina)**. Tracker item stage → "Pre-order placed" (do it when the tracker is reachable). Send the order number to Dragon on LINE; tracking number once GMMTV ships.
- Dec 28: Dragon billed #3442111 box: **2.45 kg (box 37×25×17 cm) → ฿711** to PH (actual weight 0.904 kg; charged on volume). Insurance price list: 2% of insured value (฿1,000 → ฿20 … ฿5,000 → ฿100), loss only; claims within 7 days of "Delivered". Bebi chose **no insurance** and asked for a smaller box; Dragon said dolls can't go in a smaller box → final ฿711. Lesson: plush/doll items get charged by box size, so price bulky dolls with extra shipping.

## GMMTV order #3485655 (Dec 27, 2026, to Dragon)
- MilkLove Whimsical House Fancon DVD Boxset ×1 (฿2,190, Thai shipping ฿0) for CSB-5PUWF (Bettina) — pre-order, ships from early March 2027. Tracker stage set to "Pre-order placed" Dec 28.

## 🌙 Yoonighty tab (added Dec 28, 2026 — Bebi)
- Source: LINE shop **@yoonighty** (https://shop.line.me/@yoonighty). Tab `yoo`, list `YOO`, link `#yoonighty`. 5 in-stock items, **5 slots each (shared across colors)**, `nocutoff:true` (while stocks last), ship A, `shipRate:0.5`. Colors (and raglan sizes) use the `sizes` picker.
- Ringer Tee ฿990 → ₱2,370 (Misty Grey/Space Navy/Eclipse Black) · Hoodie Sweater ฿1,990 → ₱4,950 (Dreamy Blue/Space Navy) · Stay Yoo Logo Sweater ฿1,290 (sale, was ฿1,690) → ₱3,300 · Stay Yoo Logo Tee ฿790 (sale, was ฿990) → ₱1,940 · Yoo Raglan Long Sleeve ฿1,290 → ₱3,110 (Toffee/Dark Blue × Size 1/2). Weights guessed (250/700/550/250/350 g). Sold out at the shop: Stay Yoo Cap, World Wide Yoo Hoodie, Signal Lost Tee. If the sale ends, sweater/tee prices lose money.
- Photos `img/yoo_*.jpg` = product shots from the LINE gallery (captured in the built-in browser; container can't reach obs-ect.line-scdn.net). Poster `Yoonighty-Drop.jpg` (hand-drawn boxes, sticker cutouts, our QR).
- Dec 28: size info per item in `SIZE_NOTE` (from the shop's size charts: ringer chest 45.5/len 27; hoodie chest 45.5/len 25.5; sweater free size bust 48/len 27; tee free size bust 48/len 29.5; raglan Size 1 chest 36, Size 2 chest 40, len 21.5).
- `.sizes .qty` is now a grid so the −/+ buttons line up in every size/color picker (all tabs).
- Dec 28 (Bebi): **EmiBonnie (eb_tee, eb_earhat), My Baby Girl (5) and all Photocard sets (20) are now `nocutoff:true` — open while stocks last** (were Jan 2 / Jan 17 / Jan 10). "order until" removed from metas + tab notes; banner group split (EmiBonnie vs Lunar Whole Set, which still closes Jan 2). Still dated: JJ DVD Jan 3, Lunar Whole Set Jan 2, Love of Siam Jan 10.
- Dec 28: "All-Items" poster series, one per tab (/home/claude/poster/tabs, gen.js reads /tmp/tabs.json made by /tmp/data.js from index.html; GMMTV logo corners painted out in clean/).
- Dec 28: #3442111 exported. Dragon tracking **470002557861** (dragoncouriertracking.com/#/tracking/470002557861 works in the built-in browser), PH courier **J&T JT0030528067383** (jtexpress.ph tracking page didn't show results). Dec 28: picked up 13:35 + processed at Bangkok origin hub 15:32; Dragon estimate: delivery to Cavite Fri Jan 8 by 12:00.

## Dragon 2027 price list (effective Jan 1, 2027 — Bebi, Dec 28)
- PDF "General Duty & Tax Inclusive – 1st January 2027 Dragon" (all surcharges included). **Philippines rates unchanged** vs the Dec 6 quote (Luzon/Cavite 31-C: 0.5 kg ฿349 · 1 ฿457 · 1.5 ฿530 · 2 ฿612 · 2.5 ฿711 · 3 ฿809 · 3.5 ฿935 · 4 ฿1,033 · 4.5 ฿1,144 · 5 ฿1,242 · 6 ฿1,450 · 8 ฿1,868 · 10 ฿2,285 · 15 ฿3,329 · 20 ฿4,372 · 30 ฿6,459; Pick-up 31-A slightly cheaper). 2027 increases hit USA/Canada/UK/AU/NZ/SG/Malaysia/Gulf/duty-exclusive only. Keep using `shipRate:0.5` Dragon pricing.

## Stock check (Dec 29, 2026) — no website change needed
- All open GMMTV items still available (stock_status_id 2): MilkLove/JJ/NamtanFilm back-in-stock items, 3 transparent photo sets, MuvMuv card holder, JJ DVD (pre-order closes Jan 4), EB tee + ear hat, all 20 photocard sets, Ticket to Heaven 2nd ed (English), all 12 Love of Siam items incl. ANY Bear Doll (closes Jan 11), NamtanFilm acrylic set.
- Yoonighty: our 5 items available, sale prices unchanged (cap, World Wide hoodie, Signal Lost tee sold out — not listed). My Baby Girl: our 5 available (navy, black, Wassup black, nylon set, Baby navy sold out — not listed).
- Parcels: #3431997 still "Held by Customs" on PHLPost since Dec 21 (no release yet). Dragon #3442111 arrived Manila hub Dec 29, customs inspection, ETA Cavite Jan 8.

## Place my order — automatic order saving (Dec 31, 2026; Cath/Bebi asked)
- Website modal: **✅ Place my order** → `POST` Firestore REST `orderInbox/{OID}` with `{msg, imported:false, at, v}` (msg = the same order message text as before) **and** a no-cors POST to the Apps Script web app (`ORDER_HOOK` in index.html). Success → "Order placed!" + buyer DMs only a short message with the code (`copyOrder` copies the short text when `placeState==='ok'`). Failure → falls back to the old copy-paste full message. Same form contents re-submitted reuse the placed order (no duplicates).
- Firestore rule (published Dec 31 in the console by Claude, Cath's account): `match /orderInbox/{id}` — public **create** only (id `CSB-XXXXX`, keys only msg/imported/at/v, msg < 8000 chars and must start with `CASIMIR PASA"BUY" ORDER <id>`, imported == false); read/update/delete admin only.
- Tracker: `onSnapshot(orderInbox)` → `window.importInbox` parses each non-imported msg with `parseOrder`, adds it to `orders` with `fromWeb:true` (row shows "🌐 Website"), then sets `imported:true`. Runs whenever an admin has the tracker open.
- Google Sheet **"Casimir Pasabuy Orders"** (Cath's Drive, id `1DSm4cDA56vRMyJDbOyazZqEAlacWMaWwm_nRG-uCJ1A`), tab **Orders**: one row per order (time PH, ID, buyer, handle, mobile, items, total, ship to, saved?, full msg). Bound Apps Script (`tools/order-hook/Code.gs`, project "Untitled project" → rename OK) deployed as Web app, execute as catherine.lauron26, access Anyone. Emails **angelitapunzalan1999@gmail.com** (Bebi's choice) for each new order. Web app URL is `ORDER_HOOK`. **If you change Code.gs, redeploy: Deploy → Manage deployments → edit → New version** (keeps the same URL).
- Request-a-item box was built then **parked** by Bebi (Dec 31) — not on the site.

## Jan 2, 2027 — Dragon box #3442111 arrived at home (Bebi)
- First Dragon shipment delivered (ETA was Jan 8; arrived early). To do on the tracker: CSB-8VGWA (Angela) Jewel Random Doll + CSB-QY8FA (Rizza) Jewel Headband → "Arrived at our place"; website `jj_randoll_oh` (extra Jewel doll) → on hand. Reminder set in Google Calendar Jan 2, 6 PM PH.
- Growth limit #2: this is the first successful Dragon test shipment.
- Jan 2 (Saturday run): tracker updated — CSB-QY8FA Jewel Headband + CSB-8VGWA Jewel Random Doll → "Arrived at our place" (buyer page shows "Preparing in PH"). Website `jj_randoll_oh` → `ship:'onhand'`, tag "On hand". #3431997 still "Held by Customs" (PHLPost, Dec 21) — Bebi calls PHLPost Mon Jan 4. Local shipping fee for Rizza/Angela to be collected (Bebi sends the amount).

## ✨ New tab (added Jan 2, 2027 — Bebi "yes sure" to the Saturday-run list)
- Tab `new` (after Yoonighty), list `NEW`, grouped by couple like BL (`grp`), link `#new` / `#newdrops`. 9 in-stock GMMTV items, 5 slots each, ship A, `shipRate:0.5` (Dragon), `nocutoff:true`, tag "New":
  MilkLove Acrylic Keychain (Girl Rules) ₱1,030 · MilkLove Customizable Acrylic Keychain ₱990 · MilkLove Phone Buckle ₱820 · MilkLove ID Holder Pin Keychain ₱630 · NamtanFilm Acrylic Keychain (Girl Rules) ₱1,030 · NamtanFilm Pin Set ₱720 · EmiBonnie Pin Set ₱720 · ViewMim Acrylic Keychain (Girl Rules) ₱1,030 · ViewMim Collectible Card Set ₱900. Real API weights (100–250 g).
- Photos `img/gr_ml|gr_nf|gr_vm|ml_custom|ml_buckle|ml_idholder|nf_pins|eb_pins|vm_cards.jpg` = GMMTV product images via the built-in browser (`/_next/image?url=…/product/<img_primary>`), GMMTV logo corner painted out. Banner group added. Tracker THB updated.
- Jan 2: poster "2027-01-02 New Drops + Back In Stock.jpg" (pink collage, big QR beside the handles) saved to the Drive posters folder. Made by /home/claude/nb/make.py (S1). Bebi kept all prices after the profit check: new drops ≈ ₱54–89 each (only worth it in a ≥ 1 kg Dragon box), back-in-stock dolls ≈ ₱100, bags ≈ ₱297, headbands ≈ ₱50, straps ≈ ₱62, whole sets ≈ ₱622, NF acrylic ≈ ₱148 (dolls/bags may cost more by box volume).

## Order form opens on tap (Jan 2, 2027 — Bebi)
- The checkout form (`#co-form`) is hidden until the buyer taps **Start my order →** (`#co-open`, box `#co-closed`) or the bottom bar button. `openCheckout()` checks the bag: empty → shows `#co-empty` "Your bag is empty…" and keeps the form closed; else opens the form and scrolls to `#checkout`. Once open, the bar button submits the form as before. Reason: the page was too long with the form always showing.

## My Baby Girl LINE shop check (Jan 2, 2027) — no website change needed
- 13 products on shop.line.me/@mybabygirl.club. Our 5 still available at the same prices: MBG dk.grey / baby blue / white ฿930, Wassup grey / cream ฿850.
- Sold out (not listed): Nylon set ฿2,190, MBG navy, MBG black, Wassup black, Baby navy ฿950, Baby white ฿950, 29 cap ฿1,150, My baby girl cap ฿1,090. Nothing new in stock to add.
