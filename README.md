# Amit Misthan Bhandar (Chidawa wala): ambsweets.com

Static website for **Amit Misthan Bhandar**, a traditional sweet shop in Chidawa (Chirawa),
Jhunjhunu, Rajasthan. Hosted on **GitHub Pages** with the custom domain **ambsweets.com**.

There is no build step. It is plain HTML, CSS and JavaScript.

## Pages
| File | Purpose |
|---|---|
| `index.html` | Home: hero, signature sweets, corporate band, owner section, FAQ |
| `menu.html` | Full sweets menu (each item has an "Ask price" button that opens WhatsApp) |
| `sawamani-prasad.html` | Sawamani (51 kg prasad) booking for Khatu Shyam ji, Salasar Balaji, Jeen Mata |
| `corporate-gifting.html` | Landing page for ads: gift box tiers, corporate enquiry form, FAQ |
| `gallery.html` | Photos (with lightbox), videos from `videos/`, Instagram link |
| `about.html` | Story, promise, photo credits |
| `contact.html` | WhatsApp / call cards, quick order form, map |
| `404.html` | Not-found page |
| `order.html` | Redirect from old URL |

## Common edits
- **Phone / WhatsApp numbers, Google Form link** → `js/site-config.js`
- **Owner photo** → `images/owner/owner.jpg` (square, shown in a round frame). Currently Suresh Halwai.
- **Product photos** → `images/sweets/` (keep the same file names to swap a photo; ~1200 px wide, < 300 KB)
- **Colours / fonts** → variables at the top of `css/styles.css`

## How enquiries work (no server needed)
- Every "Order on WhatsApp" button opens WhatsApp with a ready-written message.
- The corporate and order forms compose a WhatsApp message with all the details filled in.
- Optional **Google Form** (sheet + email alerts): run `_setup/create-corporate-form.gs` once at
  script.google.com (instructions inside the file), then paste the link into `js/site-config.js`.

## SEO checklist after going live
1. Google Search Console → add property `https://ambsweets.com` → submit `sitemap.xml`.
2. Create or claim a **Google Business Profile** for the shop (the biggest boost for local search) and add `https://ambsweets.com` as the website.
3. Use the same name, address and phone everywhere (Google profile, JustDial, IndiaMART, Instagram).
4. Ask happy customers for Google reviews.
