# One-off generator for the static pages of ambsweets.com
# Usage: python build.py <site_dir>
import json, sys, os

SITE = sys.argv[1]
BASE = "https://ambsweets.com/"
NAME = "Amit Misthan Bhandar"
TODAY = "2026-12-04"

INSTAGRAM = "https://www.instagram.com/ambsweets_chirawa_wala/"
JUSTDIAL = "https://www.justdial.com/Jhunjhunu/Amit-Misthan-Bhandaar-Laddu-Sawamani-Prasad-Chirawa-Near-Mandrella-Mod-Chirawa/9999P1592-1592-180225222730-S8V7_BZDET"

BUSINESS = {
    "@context": "https://schema.org",
    "@type": "FoodEstablishment",
    "@id": BASE + "#business",
    "name": NAME + " (Chidawa wala)",
    "alternateName": ["AMB Sweets", "Chidawawala Amit Misthan Bhandar", "Amit Mishtan Bhandar"],
    "description": "Since 1951, traditional sweet shop from Chidawa (Chirawa), Jhunjhunu, Rajasthan famous for Chidawa laddu and peda. Sawamani prasad booking for Khatu Shyam ji, Salasar Balaji and Jeen Mata; corporate gift boxes and bulk orders via WhatsApp and phone.",
    "url": BASE,
    "logo": BASE + "images/brand/favicon.svg",
    "image": [BASE + "images/social/og-home.jpg", BASE + "images/sweets/chidawa-boondi-laddu.jpg"],
    "telephone": "+91-6375635619",
    "contactPoint": [
        {"@type": "ContactPoint", "telephone": "+91-6375635619", "contactType": "sales", "areaServed": "IN", "availableLanguage": ["Hindi", "English"]},
        {"@type": "ContactPoint", "telephone": "+91-9694018427", "contactType": "customer service", "areaServed": "IN", "availableLanguage": ["Hindi", "English"]},
    ],
    "address": {"@type": "PostalAddress", "streetAddress": "Near Mandrela Mod, Shri Krishna Gaushala Area", "addressLocality": "Chirawa (Chidawa)", "addressRegion": "Rajasthan", "postalCode": "333026", "addressCountry": "IN"},
    "hasMap": "https://www.google.com/maps/place/amit+misthan+bhandar+chirawa/data=!4m2!3m1!1s0x3913210b196b3aab:0xe7e829f66af048d1",
    "geo": {"@type": "GeoCoordinates", "latitude": 28.24, "longitude": 75.65},
    "foundingDate": "1951",
    "sameAs": [INSTAGRAM, JUSTDIAL],
    "servesCuisine": ["Indian sweets", "Rajasthani mithai", "Rajasthani namkeen"],
    "priceRange": "₹₹",
    "areaServed": ["Chirawa", "Jhunjhunu", "Pilani", "Surajgarh", "Bagar", "Khatu Shyam", "Salasar", "Jeen Mata", "Jaipur", "Delhi NCR", "Gurugram", "Noida", "India"],
    "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "08:00", "closes": "21:00"}],
    "paymentAccepted": "Cash, UPI, Bank transfer",
    "currenciesAccepted": "INR",
}

ICON = lambda i: f'<svg aria-hidden="true"><use href="images/icons.svg#{i}"></use></svg>'

BI = lambda en, hi: f'<span class="bi">{en}<small lang="hi">{hi}</small></span>'
HL = lambda hi: f'<p class="hi-line" lang="hi">{hi}</p>'
HS = lambda hi: f' <span class="hi-sub" lang="hi">{hi}</span>'

NAV = [("index.html", "Home"), ("menu.html", "Sweets"), ("sawamani-prasad.html", "Sawamani"), ("corporate-gifting.html", "Corporate"), ("gallery.html", "Gallery"), ("about.html", "About"), ("contact.html", "Contact")]


def head(title, desc, path, schemas=(), og_type="website", image="images/social/og-home.jpg", noindex=False):
    url = BASE + ("" if path == "index.html" else path)
    ld = "\n".join(f'  <script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    robots = "noindex, follow" if noindex else "index, follow, max-image-preview:large"
    return f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="robots" content="{robots}">
  <link rel="canonical" href="{url}">
  <meta name="theme-color" content="#7b1e2b">
  <meta name="geo.region" content="IN-RJ">
  <meta name="geo.placename" content="Chirawa, Jhunjhunu">
  <meta property="og:site_name" content="{NAME}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:type" content="{og_type}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{BASE}{image}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:locale" content="en_IN">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{desc}">
  <meta name="twitter:image" content="{BASE}{image}">
  <link rel="icon" type="image/svg+xml" href="images/brand/favicon.svg">
  <link rel="apple-touch-icon" href="images/brand/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Playfair+Display:wght@600;700&family=Noto+Sans+Devanagari:wght@500;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="css/styles.css">
{ld}
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
"""


def header(active):
    items = "\n".join(
        f'          <li><a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a></li>' for h, t in NAV
    )
    return f"""  <div class="topbar">
    <div class="wrap">
      <span><span lang="hi">राम राम सा!</span> <a href="new-year.html">New Year 2027: Sawamani, gift boxes &amp; wholesale. Book now &rarr;</a></span>
      <span class="topbar-links">
        <a data-call="1" href="tel:+916375635619">+91 63756 35619</a>
        <a data-call="2" href="tel:+919694018427">+91 96940 18427</a>
      </span>
    </div>
  </div>
  <header class="site-header">
    <div class="wrap">
      <a class="brand" href="index.html" aria-label="{NAME} home">
        <span class="brand-mark" aria-hidden="true">AMB</span>
        <span class="brand-text"><strong>{NAME}</strong><span>Chidawa wala &middot; Since 1951</span></span>
      </a>
      <nav class="nav" aria-label="Main">
        <ul>
{items}
        </ul>
      </nav>
      <a class="btn btn--wa btn--sm header-cta" data-wa href="https://wa.me/916375635619">{ICON('wa')} {BI('Order on WhatsApp', 'WhatsApp पर ऑर्डर करें')}</a>
      <button class="nav-toggle" aria-label="Open menu" aria-expanded="false"><span></span></button>
    </div>
  </header>
"""


FOOTER = f"""  <footer class="site-footer">
    <div class="wrap">
      <div class="footer-grid">
        <div>
          <h3>{NAME}</h3>
          <p>Chidawa&rsquo;s famous laddu and peda, made fresh in pure desi ghee by a family of halwais. Orders on WhatsApp and phone, from a single box to corporate orders of hundreds.</p>
          <p lang="hi">चिड़ावा के मशहूर पेड़े और लड्डू, शुद्ध देसी घी में रोज़ ताज़ा। ऑर्डर के लिए फ़ोन या WhatsApp करें।</p>
          <p class="small">Near Mandrela Mod, Shri Krishna Gaushala Area, Chirawa (Chidawa), Jhunjhunu, Rajasthan 333026</p>
        </div>
        <div>
          <h3>Explore</h3>
          <ul>
            <li><a href="menu.html">Our Sweets</a></li>
            <li><a href="sawamani-prasad.html">Sawamani Prasad Booking</a></li>
            <li><a href="corporate-gifting.html">Corporate Gifting</a></li>
            <li><a href="gallery.html">Gallery</a></li>
            <li><a href="about.html">Our Story</a></li>
            <li><a href="contact.html">Contact &amp; Location</a></li>
          </ul>
        </div>
        <div>
          <h3>Popular</h3>
          <ul>
            <li><a href="menu.html#laddu">Chidawa Laddu</a></li>
            <li><a href="menu.html#peda">Malai &amp; Kesariya Peda</a></li>
            <li><a href="menu.html#katli">Kaju Katli</a></li>
            <li><a href="menu.html#namkeen">Namkeen</a></li>
            <li><a href="corporate-gifting.html#boxes">Diwali Gift Boxes</a></li>
          </ul>
        </div>
        <div>
          <h3>Order / Enquire</h3>
          <ul>
            <li>WhatsApp: <a data-wa href="https://wa.me/916375635619">+91 63756 35619</a></li>
            <li>Call: <a data-call="1" href="tel:+916375635619">+91 63756 35619</a></li>
            <li>Call: <a data-call="2" href="tel:+919694018427">+91 96940 18427</a></li>
            <li>Instagram: <a href="{INSTAGRAM}" target="_blank" rel="noopener">@ambsweets_chirawa_wala</a></li>
            <li>JustDial: <a href="{JUSTDIAL}" target="_blank" rel="noopener">See our listing &amp; reviews</a></li>
            <li>Open daily, 8:00 AM &ndash; 9:00 PM<br><span lang="hi">रोज़ खुला: सुबह 8 से रात 9 बजे</span></li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom">
        <span>&copy; <span data-year>2026</span> {NAME}, Chidawa. Since 1951.</span>
        <span><a href="about.html#photo-credits">Photo credits</a></span>
      </div>
    </div>
  </footer>

  <a class="wa-float" data-wa href="https://wa.me/916375635619" aria-label="Chat on WhatsApp">{ICON('wa')}</a>
  <nav class="action-bar" aria-label="Quick contact">
    <a class="call" data-call="1" href="tel:+916375635619">{ICON('phone')}<span>Call &middot; <span lang="hi">कॉल</span></span></a>
    <a class="wa" data-wa href="https://wa.me/916375635619">{ICON('wa')}WhatsApp</a>
    <a class="corp" href="corporate-gifting.html#quote">{ICON('gift')}<span>Bulk &middot; <span lang="hi">थोक</span></span></a>
  </nav>

  <script src="js/site-config.js"></script>
  <script src="js/main.js"></script>
</body>
</html>
"""


def crumbs_ld(*pairs):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + ("" if p == "index.html" else p)} for i, (n, p) in enumerate(pairs)]}


def faq_block(faqs):
    html = '      <div class="faq">\n' + "\n".join(
        f"        <details{' lang=\"hi\"' if any('\u0900' <= ch <= '\u097f' for ch in q) else ''}><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs) + "\n      </div>"
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    return html, ld


def card(img, alt, title, hindi, text, product, tag=None, w=1200, h=900):
    t = f'<span class="tag{" tag--gold" if tag in ("Seasonal", "Gift") else ""}">{tag}</span>' if tag else ""
    return f"""        <article class="card">
          <div class="card-media">{t}<img src="images/sweets/{img}" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async"></div>
          <div class="card-body">
            <h3>{title}</h3>
            <span class="hi" lang="hi">{hindi}</span>
            <p>{text}</p>
            <div class="card-actions">
              <a class="btn btn--wa btn--sm" data-wa-product="{product}" href="https://wa.me/916375635619">{ICON('wa')} {BI('Order on WhatsApp', 'ऑर्डर करें')}</a>
            </div>
          </div>
        </article>"""


def write(name, html):
    with open(os.path.join(SITE, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", name, len(html))


OWNER = f"""      <div class="owner">
        <div class="owner-photo">
          <!-- Owner photo: images/owner/owner.jpg (square works best) -->
          <img src="images/owner/owner.jpg" data-fallback="images/owner/placeholder.svg" alt="Suresh Halwai, owner of {NAME}, Chidawa" width="520" height="520" loading="lazy">
        </div>
        <div>
          <span class="eyebrow">Meet the family &middot; Since 1951</span>
          <blockquote lang="hi">1951 से चिड़ावा में, तीन पीढ़ियों का अनुभव। हर लड्डू और पेड़ा वैसे ही बनता है जैसे हमारे बुज़ुर्गों ने सिखाया: शुद्ध देसी घी, धीमी आँच और ताज़ा मावा।</blockquote>
          <p class="muted">In Chidawa since 1951, now in our third and fourth generations. Every laddu and peda is made the way our elders taught us, with pure desi ghee, slow cooking and fresh mawa. When you call, a family member answers.</p>
          <p class="sig"><strong>Suresh Halwai</strong><span>Owner, with brothers Rajendra, Pradeep &amp; Manoj Halwai</span></p>
          <div class="btn-row mt-2">
            <a class="btn btn--call" data-call="1" href="tel:+916375635619">{ICON('phone')} {BI('Talk to us', 'हमसे बात करें')}</a>
            <a class="btn btn--wa" data-wa href="https://wa.me/916375635619">{ICON('wa')} WhatsApp</a>
          </div>
        </div>
      </div>"""

# ------------------------------------------------------------------ HOME
home_faqs = [
    ("How do I place an order?", "Message us on WhatsApp at +91 63756 35619 or call +91 63756 35619 / +91 96940 18427. Tell us the sweets, quantity and date. We confirm today&rsquo;s price, delivery or pickup, and payment by UPI or bank transfer."),
    ("Do you take corporate and bulk orders?", "Yes. We regularly pack 50 to 1,000+ gift boxes for companies, weddings and festivals. Share your budget per box and quantity on our <a href=\"corporate-gifting.html#quote\">corporate enquiry form</a> and we will send a quotation."),
    ("Do you deliver outside Chidawa?", "Yes, we deliver across India, including Delhi NCR, Jaipur, Mumbai and Bengaluru. The delivery charges and timeline depend on the quantity and location, so call or WhatsApp us and we will work it out with you."),
    ("How long do your sweets stay fresh?", "Laddu, kaju katli and soan papdi usually stay fresh for 7&ndash;10 days, and milk sweets like peda and milk cake for 3&ndash;5 days when kept cool. We pack corporate orders as close to dispatch as possible."),
    ("सवामणी कैसे बुक करें?", "सवामणी (लगभग 51 किलो प्रसाद) के लिए WhatsApp +91 63756 35619 पर मंदिर का नाम, तारीख और प्रसाद (लड्डू, पेड़ा आदि) बताइए, या <a href=\"sawamani-prasad.html#book\">बुकिंग फ़ॉर्म</a> भरें। कम से कम 2-3 दिन पहले बुक करें।"),
    ("ऑर्डर कैसे करें?", "WhatsApp (+91 63756 35619) पर मैसेज करें या +91 63756 35619 / +91 96940 18427 पर कॉल करें। मिठाई, मात्रा और तारीख बताइए। हम आज का भाव और डिलीवरी बता देंगे। भुगतान UPI या बैंक ट्रांसफ़र से होता है।"),
    ("क्या आप चिड़ावा से बाहर भी मिठाई भेजते हैं?", "हाँ, थोक और कंपनी के ऑर्डर दिल्ली NCR, जयपुर और दूसरे शहरों में भेजे जाते हैं। खर्च और समय मात्रा और जगह के हिसाब से बताया जाता है।"),
    ("What makes Chidawa peda and laddu special?", "Chidawa (Chirawa) in Jhunjhunu is known across Rajasthan for its peda. Fresh khoa is slow-cooked until it caramelises lightly, giving the peda its grainy texture and rich flavour. Our laddu is made in pure desi ghee with the same patience."),
]
faq_html, faq_ld = faq_block(home_faqs)

home = head(
    "Chidawa Laddu & Peda | Amit Misthan Bhandar – Corporate Sweet Gift Boxes",
    "Amit Misthan Bhandar, Chidawa (Chirawa): famous Chidawa laddu, malai peda, kaju katli & Rajasthani mithai in pure desi ghee. Since 1951. Sawamani booking for Khatu Shyam, Salasar & Jeen Mata. Namkeen. Delivery across India. सवामणी बुकिंग।",
    "index.html",
    [BUSINESS, {"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "url": BASE}, faq_ld],
) + header("index.html") + f"""
  <main id="main">
    <section class="hero">
      <div class="wrap">
        <div class="hero-copy">
          <span class="eyebrow">Chidawa wala &middot; Jhunjhunu, Rajasthan</span>
          <h1>Chidawa&rsquo;s famous <em>Laddu &amp; Peda</em>, made the traditional way.</h1>
          {HL('चिड़ावा के मशहूर लड्डू-पेड़े, शुद्ध देसी घी में, रोज़ ताज़ा।')}
          <p class="lead">Pure desi ghee, fresh khoa and recipes handed down through generations. Order a box for home, Sawamani for Khatu Shyam ji, Salasar Balaji or Jeen Mata, or hundreds of gift boxes for your company. One WhatsApp message is enough.</p>
          <ul class="hero-badges">
            <li>Pure desi ghee</li>
            <li>Made fresh daily</li>
            <li>Corporate &amp; bulk orders</li>
            <li>Delivery across India</li>
          </ul>
          <div class="btn-row">
            <a class="btn btn--wa" data-wa href="https://wa.me/916375635619">{ICON('wa')} {BI('Order on WhatsApp', 'WhatsApp पर ऑर्डर करें')}</a>
            <a class="btn btn--call" data-call="1" href="tel:+916375635619">{ICON('phone')} {BI('Call Now', 'अभी कॉल करें')}</a>
            <a class="btn btn--ghost" href="corporate-gifting.html">{ICON('gift')} {BI('Corporate Gifting', 'कंपनी / थोक ऑर्डर')}</a>
          </div>
          <p class="hero-note">No online checkout. You speak to us directly, and we confirm the price, packing and delivery personally.</p>
          <p class="hero-note" lang="hi">ऑर्डर के लिए सीधे WhatsApp या फ़ोन करें। दाम, पैकिंग और डिलीवरी हम खुद बताएँगे।</p>
        </div>
        <div class="hero-visual">
          <div class="main"><img src="images/sweets/chidawa-boondi-laddu.jpg" alt="Box of fresh Chidawa boondi laddu with almonds from Amit Misthan Bhandar" width="930" height="1200" fetchpriority="high"></div>
          <div class="float float--a"><img src="images/sweets/chidawa-malai-peda.jpg" alt="Malai peda topped with pistachio, Chidawa style" width="968" height="1200" loading="lazy"></div>
          <div class="stamp"><span>Since</span><strong>1951</strong></div>
        </div>
      </div>
    </section>

    <section class="trust" aria-label="Why customers trust us">
      <div class="wrap">
        <div class="trust-item"><strong>Pure Desi Ghee</strong><span>No vanaspati, ever</span></div>
        <div class="trust-item"><strong>Since 1951</strong><span>Three generations of halwais</span></div>
        <div class="trust-item"><strong>50 &ndash; 1000+ Boxes</strong><span>Corporate &amp; wedding orders</span></div>
        <div class="trust-item"><strong>Sawamani Booking</strong><span>Khatu &middot; Salasar &middot; Jeen Mata</span></div>
      </div>
    </section>

    <section class="section" id="sweets">
      <div class="wrap">
        <div class="section-head">
          <span class="eyebrow">Our signature sweets</span>
          <h2>What Chidawa is famous for</h2>
          {HL('चिड़ावा की पहचान: हमारी ख़ास मिठाइयाँ')}
          <p>Tap &ldquo;Order on WhatsApp&rdquo; on any sweet and your message is ready to send. We reply with today&rsquo;s rate and availability.</p>
        </div>
        <div class="grid grid--products">
{card("chidawa-boondi-laddu.jpg", "Chidawa boondi laddu with almonds and pistachio", "Chidawa Boondi Laddu", "चिड़ावा के बूंदी लड्डू", "Our best-known sweet: soft boondi bound in pure desi ghee with almonds, pista and a hint of elaichi. Ideal for celebrations and prasad.", "Chidawa Boondi Laddu", "Signature", 930, 1200)}
{card("chidawa-malai-peda.jpg", "Malai peda topped with crushed pistachio", "Malai Peda", "मलाई पेड़ा", "Slow-cooked fresh khoa, lightly sweet and grainy, finished with pistachio. This is the peda Chidawa is known for across Rajasthan.", "Malai Peda", "Bestseller", 968, 1200)}
{card("kesariya-peda.jpg", "Kesariya saffron peda with pistachio", "Kesariya Peda", "केसरिया पेड़ा", "Saffron-scented peda with a royal golden colour. A favourite for weddings, poojas and premium gift boxes.", "Kesariya Peda", None, 1200, 995)}
{card("kaju-katli.jpg", "Kaju katli diamonds with silver varq", "Kaju Katli", "काजू कतली", "Thin diamonds of premium cashew with silver varq. The most requested sweet in our corporate Diwali boxes.", "Kaju Katli", "Gift favourite")}
{card("besan-laddu.jpg", "Stack of golden besan laddu", "Besan Laddu", "बेसन के लड्डू", "Roasted gram flour slow-cooked in desi ghee until nutty and aromatic. It melts in the mouth and keeps well while travelling.", "Besan Laddu", None, 1200, 800)}
{card("ghevar.jpg", "Rajasthani ghevar close-up", "Ghevar", "घेवर", "Rajasthan&rsquo;s honeycomb sweet, available plain, malai or kesar. Made fresh for Teej, Raksha Bandhan and the monsoon season.", "Ghevar", "Seasonal", 1200, 800)}
        </div>
        <p class="center mt-3"><a class="btn btn--ghost" href="menu.html">See all sweets &rarr;</a></p>
      </div>
    </section>


    <section class="section saw-band" id="sawamani">
      <div class="wrap">
        <div class="split">
          <div>
            <span class="eyebrow">Sawamani prasad booking</span>
            <h2>Book your Sawamani with us</h2>
            {HL('खाटू श्याम जी, सालासर बालाजी और जीण माता के लिए सवामणी बुकिंग')}
            <p>Sawamani (सवा मन) is the offering of about <strong>51 kg of prasad</strong> made when a mannat is fulfilled. We have prepared Sawamani for devotees for decades, made fresh in pure desi ghee and packed carefully for the temple.</p>
            <div class="temples">
              <div class="temple"><strong>Khatu Shyam ji</strong><span lang="hi">खाटू श्याम जी</span></div>
              <div class="temple"><strong>Salasar Balaji</strong><span lang="hi">सालासर बालाजी</span></div>
              <div class="temple"><strong>Jeen Mata</strong><span lang="hi">जीण माता</span></div>
            </div>
            <div class="btn-row">
              <a class="btn btn--gold" href="sawamani-prasad.html#book">{ICON('form')} {BI('Book Sawamani', 'सवामणी बुक करें')}</a>
              <a class="btn btn--wa" data-wa="राम राम जी! मुझे सवामणी बुक करनी है। मंदिर: __ , तारीख: __" href="https://wa.me/916375635619">{ICON('wa')} WhatsApp</a>
            </div>
          </div>
          <div class="split-media"><img src="images/sweets/motichoor-laddu.jpg" alt="Laddu prasad being prepared in bulk for Sawamani" width="1200" height="801" loading="lazy"></div>
        </div>
      </div>
    </section>

    <section class="section section--alt">
      <div class="wrap">
        <div class="corp-band">
          <div class="split">
            <div>
              <span class="eyebrow">For companies &amp; HR teams</span>
              <h2>Gifting 100&ndash;500 employees this Diwali?</h2>
              <p>Give your team and clients something they will remember: authentic Chidawa sweets in elegant gift boxes, with your company&rsquo;s greeting card inside. Tell us your budget per box and we&rsquo;ll suggest the best combination.</p>
              <div class="stats">
                <div><strong>Custom</strong><span>sweet mix</span></div>
                <div><strong>Your</strong><span>branding &amp; card</span></div>
                <div><strong>Bulk</strong><span>pricing</span></div>
              </div>
              <div class="btn-row">
                <a class="btn btn--light" href="corporate-gifting.html#quote">{ICON('form')} Get a Corporate Quote</a>
                <a class="btn btn--wa" data-wa="Ram Ram ji! I'm enquiring about corporate gift boxes for our company. Please share options and pricing." href="https://wa.me/916375635619">{ICON('wa')} Discuss on WhatsApp</a>
              </div>
            </div>
            <div class="split-media"><img src="images/gallery/assorted-sweets-box.jpg" alt="Premium assorted mithai and dry fruit gift box for corporate gifting" width="1280" height="964" loading="lazy"></div>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head">
          <span class="eyebrow">How ordering works</span>
          <h2>Personal service, just like at the shop</h2>
          {HL('ऑर्डर कैसे करें? बिल्कुल दुकान जैसा')}
          <p>We&rsquo;re a family-run sweet shop, not an app. You talk to a real person who knows every sweet.</p>
        </div>
        <div class="steps">
          <div class="step"><h3>Message or call{HS('मैसेज या कॉल करें')}</h3><p>WhatsApp <strong>+91 63756 35619</strong> or call us. Corporate buyers can also fill the enquiry form.</p></div>
          <div class="step"><h3>Tell us what you need{HS('क्या चाहिए, बताइए')}</h3><p>Which sweets, how many kg or boxes, the date, and the delivery city.</p></div>
          <div class="step"><h3>Get your quote{HS('दाम पक्का करें')}</h3><p>We confirm price, packing and delivery. Pay by UPI or bank transfer.</p></div>
          <div class="step"><h3>Fresh &amp; on time{HS('ताज़ा और समय पर')}</h3><p>Sweets are made fresh, packed with care and delivered, or kept ready for pickup.</p></div>
        </div>
      </div>
    </section>

    <section class="section section--alt">
      <div class="wrap">
{OWNER}
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="split split--rev">
          <div class="split-media"><img src="images/sweets/besan-laddu.jpg" alt="Fresh besan laddu stacked for a wedding order" width="1200" height="800" loading="lazy"></div>
          <div>
            <span class="eyebrow">For every occasion</span>
            <h2>Weddings, festivals, prasad &amp; more</h2>
            {HL('शादी, त्योहार, प्रसाद: हर मौके की मिठाई')}
            <ul class="checklist">
              <li><strong>Diwali, Holi, Raksha Bandhan</strong>: festive boxes for family and staff</li>
              <li><strong>Weddings &amp; engagements</strong>: laddu, peda and mithai in bulk, plus shagun boxes</li>
              <li><strong>Sawamani &amp; prasad for Khatu Shyam ji, Salasar Balaji &amp; Jeen Mata</strong>: <a href="sawamani-prasad.html">book here</a></li>
              <li><strong>Weddings &amp; functions</strong>: complete halwai service for the whole event</li>
              <li><strong>Office celebrations</strong>: launches, milestones and client visits</li>
              <li><strong>Griha pravesh, birthdays &amp; poojas</strong></li>
            </ul>
            <div class="btn-row">
              <a class="btn btn--wa" data-wa="राम राम जी! मुझे एक मौके के लिए मिठाई चाहिए। मात्रा और भाव बताइए।" href="https://wa.me/916375635619">{ICON('wa')} {BI('Plan my order', 'ऑर्डर प्लान करें')}</a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="section section--alt">
      <div class="wrap">
        <div class="section-head">
          <span class="eyebrow">Questions</span>
          <h2>Frequently asked</h2>
        </div>
{faq_html}
      </div>
    </section>

    <section class="section section--dark cta-band">
      <div class="wrap">
        <h2>Craving real Chidawa mithai?</h2>
        {HL('असली चिड़ावा की मिठाई चाहिए? बस एक मैसेज कीजिए।')}
        <p>Send us a message and we&rsquo;ll take it from there.</p>
        <div class="btn-row">
          <a class="btn btn--wa" data-wa href="https://wa.me/916375635619">{ICON('wa')} WhatsApp +91 63756 35619</a>
          <a class="btn btn--light" data-call="2" href="tel:+919694018427">{ICON('phone')} Call +91 96940 18427</a>
        </div>
      </div>
    </section>
  </main>

""" + FOOTER
write("index.html", home)

# ------------------------------------------------------------------ MENU
HI_NAMES = {"Chidawa Boondi Laddu": "चिड़ावा बूंदी लड्डू", "Motichoor Laddu": "मोतीचूर लड्डू", "Besan Laddu": "बेसन लड्डू", "Dry Fruit Laddu": "ड्राई फ्रूट लड्डू",
    "Til / Gond Laddu (winter)": "तिल / गोंद लड्डू", "Malai Peda": "मलाई पेड़ा", "Kesariya Peda": "केसरिया पेड़ा", "Brown (Bhuna) Peda": "भुना पेड़ा",
    "Kaju Katli": "काजू कतली", "Milk Cake": "मिल्क केक", "Milk Barfi": "मावा बर्फ़ी", "Soan Papdi": "सोन पापड़ी", "Ghevar": "घेवर",
    "Gajak &amp; Til Patti": "गजक और तिल पट्टी", "Sweets for Holi &amp; Diwali": "होली-दिवाली स्पेशल", "Assorted Mithai Gift Box": "मिक्स मिठाई गिफ़्ट बॉक्स",
    "Corporate Gift Boxes": "कंपनी गिफ़्ट बॉक्स", "Prasad Packs": "प्रसाद पैक", "Sawamani Prasad (51 kg)": "सवामणी प्रसाद", "Shagun Packs": "शगुन पैक", "Mawa (Wholesale)": "मावा (थोक)", "Rajasthani Namkeen": "राजस्थानी नमकीन", "Namkeen in Bulk": "थोक नमकीन"}

def item(name, desc, product=None):
    return f"""          <div class="menu-item"><div><h3>{name}{HS(HI_NAMES[name]) if name in HI_NAMES else ""}</h3><p>{desc}</p></div><a class="btn btn--wa btn--sm" data-wa-product="{product or name.split(' <')[0]}" href="https://wa.me/916375635619">{ICON('wa')} {BI('Ask price', 'भाव पूछें')}</a></div>"""

menu_sections = [
    ("laddu", "Laddu <span class=\"hi\" lang=\"hi\">लड्डू</span>", [
        ("Chidawa Boondi Laddu", "Our signature, made with desi ghee, almonds and pista"),
        ("Motichoor Laddu", "Fine boondi, soft and juicy, a favourite for weddings"),
        ("Besan Laddu", "Slow-roasted gram flour and pure ghee"),
        ("Dry Fruit Laddu", "Loaded with cashew, almond, pista and dates"),
        ("Til / Gond Laddu (winter)", "Seasonal, warming winter speciality"),
    ]),
    ("peda", "Peda <span class=\"hi\" lang=\"hi\">पेड़ा</span>", [
        ("Malai Peda", "The famous Chidawa peda made from fresh khoa"),
        ("Kesariya Peda", "Saffron peda for poojas and gifting"),
        ("Brown (Bhuna) Peda", "Deeply roasted khoa with a caramel note"),
    ]),
    ("katli", "Barfi, Katli &amp; More <span class=\"hi\" lang=\"hi\">बर्फ़ी, कतली</span>", [
        ("Kaju Katli", "Premium cashew diamonds with silver varq"),
        ("Milk Cake", "Grainy, caramelised Rajasthani kalakand-style cake"),
        ("Milk Barfi", "Classic soft khoa barfi"),
        ("Soan Papdi", "Flaky, light and long-lasting, great for gifting"),
    ]),
    ("namkeen", "Namkeen <span class=\"hi\" lang=\"hi\">नमकीन</span>", [
        ("Rajasthani Namkeen", "Fresh, made in-house. Ask us for today&rsquo;s varieties"),
        ("Namkeen in Bulk", "For weddings, functions, Sawamani and gift boxes"),
    ]),
    ("seasonal", "Seasonal Specials <span class=\"hi\" lang=\"hi\">मौसमी मिठाइयाँ</span>", [
        ("Ghevar", "Plain, malai and kesar, for Teej and Rakhi season"),
        ("Gajak &amp; Til Patti", "Winter speciality", "Gajak"),
        ("Sweets for Holi &amp; Diwali", "Ask for the festival specials", "Festival specials"),
    ]),
    ("boxes", "Gift Boxes &amp; Prasad <span class=\"hi\" lang=\"hi\">गिफ़्ट बॉक्स और प्रसाद</span>", [
        ("Assorted Mithai Gift Box", "Mix of laddu, peda, katli and barfi, 500 g / 1 kg"),
        ("Corporate Gift Boxes", "Custom mix, branding and bulk pricing. <a href=\"corporate-gifting.html\">See details</a>", "Corporate Gift Boxes"),
        ("Prasad Packs", "Smaller prasad packs for temple visits and poojas"),
        ("Sawamani Prasad (51 kg)", "For Khatu Shyam ji, Salasar Balaji &amp; Jeen Mata. <a href=\"sawamani-prasad.html\">Book Sawamani</a>", "Sawamani Prasad"),
        ("Shagun Packs", "For weddings and ceremonies"),
        ("Mawa (Wholesale)", "Fresh mawa in bulk for halwais and functions"),
    ]),
]
menu_html = ""
for sid, title, items in menu_sections:
    rows = "\n".join(item(*i) if len(i) == 3 else item(i[0], i[1]) for i in items)
    menu_html += f"""        <div class="menu-cat" id="{sid}">
          <h2>{title}</h2>
          <div class="menu-list">
{rows}
          </div>
        </div>
"""

gal = [("chidawa-boondi-laddu.jpg", "Chidawa Boondi Laddu"), ("chidawa-malai-peda.jpg", "Malai Peda"), ("kesariya-peda.jpg", "Kesariya Peda"), ("kaju-katli.jpg", "Kaju Katli"),
       ("besan-laddu.jpg", "Besan Laddu"), ("milk-cake.jpg", "Milk Cake"), ("soan-papdi.jpg", "Soan Papdi"), ("barfi.jpg", "Milk Barfi")]
gallery_html = "\n".join(f'          <figure><img src="images/sweets/{f}" alt="{c}, Amit Misthan Bhandar Chidawa" loading="lazy" width="600" height="600"><figcaption>{c}</figcaption></figure>' for f, c in gal)

menu_ld = {"@context": "https://schema.org", "@type": "Menu", "name": NAME + " Sweets Menu", "url": BASE + "menu.html",
           "hasMenuSection": [{"@type": "MenuSection", "name": t.split(" <")[0].replace("&amp;", "&"), "hasMenuItem": [{"@type": "MenuItem", "name": i[0].replace("&amp;", "&"), "description": i[1].split(" <")[0]} for i in its]} for _, t, its in menu_sections]}

menu = head(
    "Sweets Menu: Chidawa Laddu, Peda, Kaju Katli & Ghevar | Amit Misthan Bhandar",
    "Full menu of Amit Misthan Bhandar, Chidawa: boondi & motichoor laddu, malai & kesariya peda, kaju katli, milk cake, soan papdi, ghevar, namkeen, gift boxes and prasad packs. Ask today's price on WhatsApp. चिड़ावा की मिठाइयाँ।",
    "menu.html", [crumbs_ld(("Home", "index.html"), ("Our Sweets", "menu.html")), menu_ld],
) + header("menu.html") + f"""
  <main id="main">
    <section class="page-hero">
      <div class="wrap">
        <p class="crumbs"><a href="index.html">Home</a> / Our Sweets</p>
        <h1>Our Sweets</h1>
        {HL('हमारी मिठाइयाँ: आज का भाव जानने के लिए “भाव पूछें” दबाएँ')}
        <p>Everything is made fresh in our Chidawa kitchen. Prices change with the season and the cost of ghee and dry fruits, so tap <strong>Ask price</strong> and we&rsquo;ll reply with today&rsquo;s rate.</p>
      </div>
    </section>

    <section class="section--tight">
      <div class="wrap">
        <div class="gallery">
{gallery_html}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap prose">
{menu_html}        <div class="corp-band center">
          <h2>Ordering for an office or a wedding?</h2>
          <p>Bulk orders get special pricing and custom packing.</p>
          <div class="btn-row" style="justify-content:center">
            <a class="btn btn--light" href="corporate-gifting.html#quote">{ICON('form')} Corporate / Bulk Enquiry</a>
            <a class="btn btn--wa" data-wa href="https://wa.me/916375635619">{ICON('wa')} WhatsApp Us</a>
          </div>
        </div>
      </div>
    </section>
  </main>

""" + FOOTER
write("menu.html", menu)

# ------------------------------------------------------------------ CORPORATE
corp_faqs = [
    ("What is the minimum order for corporate gifting?", "We usually start corporate orders from 25 boxes. For smaller quantities you can order directly on WhatsApp."),
    ("Can you add our company logo or greeting card?", "Yes. We can add a printed greeting card or sticker with your logo and message, and branded sleeves can be arranged for larger orders. Share your artwork when you enquire."),
    ("How far in advance should we order for Diwali?", "For Diwali and New Year, please enquire 2&ndash;3 weeks in advance, especially for 200+ boxes, because our festival calendar fills up quickly. Smaller orders can often be managed within a few days."),
    ("Do you deliver to offices in Delhi, Gurugram and Noida?", "Yes, and anywhere else in India. Delivery charges and timelines depend on quantity and location and are included in your quotation. We are happy to discuss the details on a call."),
    ("Can you deliver to individual employee addresses?", "For multi-address delivery, share the list with us and we will quote courier charges separately."),
    ("Do you provide an invoice?", "Yes, we provide a proper invoice for corporate orders. Please mention your company billing details in the enquiry."),
]
corp_faq_html, corp_faq_ld = faq_block(corp_faqs)

def box(name, rng, items, featured=False, msg=""):
    lis = "".join(f"<li>{i}</li>" for i in items)
    return f"""          <div class="box-card{' featured' if featured else ''}">
            <h3>{name}</h3>
            <div class="range">{rng} <small>per box*</small></div>
            <ul>{lis}</ul>
            <a class="btn btn--ghost btn--block" data-wa="Ram Ram ji! We're interested in the *{name}* corporate box. Quantity: __ boxes, Delivery city: __, Date: __" href="https://wa.me/916375635619">Enquire for {name}</a>
          </div>"""

boxes = "\n".join([
    box("Classic Mithai Box", "₹300 &ndash; ₹600", ["500 g assorted: boondi laddu, peda, barfi", "Elegant printed box", "Greeting card with your message", "Optional namkeen pack", "Best for large teams"]),
    box("Premium Festive Box", "₹600 &ndash; ₹1,200", ["Kaju katli, kesariya peda, besan laddu, soan papdi", "Rigid gift box with partitions", "Company logo card / sticker", "Most popular for Diwali"], True),
    box("Royal Dry Fruit Hamper", "₹1,200 &ndash; ₹3,000+", ["Premium mithai + dry fruits", "Luxury box or wooden hamper", "Custom branding & sleeve", "For clients, leaders & partners"]),
])

corp = head(
    "Corporate Diwali Sweet Gift Boxes in Delhi NCR | Bulk Mithai Orders – Amit Misthan Bhandar",
    "Corporate sweet gift boxes for employees & clients: authentic Chidawa laddu, peda & kaju katli with your logo card. Bulk orders of 25–1000+ boxes delivered to Delhi NCR and across India. Get a quote.",
    "corporate-gifting.html",
    [crumbs_ld(("Home", "index.html"), ("Corporate Gifting", "corporate-gifting.html")),
     {"@context": "https://schema.org", "@type": "Service", "serviceType": "Corporate sweet gift boxes and bulk mithai orders", "provider": {"@id": BASE + "#business"},
      "areaServed": ["Delhi NCR", "Gurugram", "Noida", "Jaipur", "Rajasthan", "India"], "url": BASE + "corporate-gifting.html"},
     corp_faq_ld],
) + header("corporate-gifting.html") + f"""
  <main id="main">
    <section class="hero">
      <div class="wrap">
        <div class="hero-copy">
          <span class="eyebrow">Corporate &amp; bulk gifting</span>
          <h1>Sweet gift boxes your team will <em>actually remember</em>.</h1>
          {HL('कंपनी और थोक ऑर्डर: 25 से 1000+ डिब्बे')}
          <p class="lead">Authentic Chidawa laddu, peda and kaju katli, fresh-made in pure desi ghee and packed in elegant boxes with your company&rsquo;s card. For Diwali, New Year, client gifting and celebrations, from 25 to 1,000+ boxes.</p>
          <ul class="hero-badges">
            <li>Custom sweet mix</li>
            <li>Logo card / branding</li>
            <li>Delivery across India</li>
            <li>Invoice provided</li>
          </ul>
          <div class="btn-row">
            <a class="btn btn--gold" href="#quote">{ICON('form')} Get a Quote</a>
            <a class="btn btn--wa" data-wa="Ram Ram ji! I'm enquiring about corporate gift boxes for our company. Please share options and pricing." href="https://wa.me/916375635619">{ICON('wa')} WhatsApp</a>
            <a class="btn btn--call" data-call="1" href="tel:+916375635619">{ICON('phone')} Call</a>
          </div>
        </div>
        <div class="hero-visual">
          <div class="main"><img src="images/gallery/assorted-sweets-box.jpg" alt="Premium corporate mithai gift box with assorted sweets and dry fruits" width="1280" height="964" fetchpriority="high"></div>
          <div class="float float--a"><img src="images/sweets/kaju-katli.jpg" alt="Kaju katli for corporate Diwali gifts" width="1200" height="900" loading="lazy"></div>
        </div>
      </div>
    </section>

    <section class="trust" aria-label="Corporate highlights">
      <div class="wrap">
        <div class="trust-item"><strong>25 &ndash; 1000+</strong><span>boxes per order</span></div>
        <div class="trust-item"><strong>Fresh-made</strong><span>packed close to dispatch</span></div>
        <div class="trust-item"><strong>Your branding</strong><span>card, sticker or sleeve</span></div>
        <div class="trust-item"><strong>One contact</strong><span>owner-handled orders</span></div>
      </div>
    </section>

    <section class="section" id="boxes">
      <div class="wrap">
        <div class="section-head">
          <span class="eyebrow">Gift box options</span>
          <h2>Pick a starting point, and we&rsquo;ll customise it</h2>
          <p>Every box can be adjusted to your budget, dietary preferences and team size.</p>
        </div>
        <div class="grid grid--3">
{boxes}
        </div>
        <p class="center small muted mt-2">*Indicative ranges. The final price depends on the sweets chosen, packaging, quantity and delivery location. Ask for a free quote.</p>
      </div>
    </section>

    <section class="section section--alt">
      <div class="wrap">
        <div class="split">
          <div class="split-media"><img src="images/sweets/chidawa-boondi-laddu.jpg" alt="Fresh Chidawa boondi laddu packed in a gift box" width="930" height="1200" loading="lazy" style="object-position:center 30%"></div>
          <div>
            <span class="eyebrow">Why companies choose us</span>
            <h2>More than a box of sweets</h2>
            <ul class="checklist">
              <li><strong>A story worth gifting</strong>: Chidawa&rsquo;s famous peda and laddu, from a family of halwais in Chidawa since 1951</li>
              <li><strong>Real ingredients</strong>: pure desi ghee, fresh khoa, premium cashews, no shortcuts</li>
              <li><strong>Made to order</strong>: we cook for your order rather than sending stock off the shelf</li>
              <li><strong>Owner-handled</strong>: one person tracks your order from quote to delivery</li>
              <li><strong>Flexible</strong>: mix sweets, add dry fruits, add your card, split deliveries</li>
            </ul>
            <p class="muted small">Great for: Diwali &middot; New Year &middot; Holi &middot; Raksha Bandhan &middot; employee onboarding &middot; client &amp; dealer gifting &middot; office launches &middot; weddings</p>
          </div>
        </div>
      </div>
    </section>

    <section class="section" id="quote">
      <div class="wrap corp-layout">
        <div class="sticky">
          <span class="eyebrow">Free quotation</span>
          <h2>Tell us about your requirement</h2>
          <p>Fill in the details and tap <strong>Send enquiry</strong>. WhatsApp opens with your enquiry ready to send. We usually reply with options and a quotation within a few hours.</p>
          {HL('हिंदी में बात करना आसान लगे तो सीधे कॉल करें। हम खुद आपकी ज़रूरत समझकर बताएँगे।')}
          <ul class="checklist">
            <li>No commitment, just a quote</li>
            <li>We can share photos and samples of the boxes</li>
            <li>Prefer email or a form? Use the Google Form link below the enquiry form</li>
          </ul>
          <div class="btn-row">
            <a class="btn btn--call" data-call="1" href="tel:+916375635619">{ICON('phone')} +91 63756 35619</a>
            <a class="btn btn--ghost" data-call="2" href="tel:+919694018427">{ICON('phone')} +91 96940 18427</a>
          </div>
        </div>

        <form class="form-card" data-wa-form="Corporate Gifting Enquiry" novalidate>
          <div class="form-grid two">
            <div class="field"><label for="c-name">Your name <span class="req">*</span></label><input id="c-name" name="name" data-label="Name" required autocomplete="name"></div>
            <div class="field"><label for="c-phone">Phone / WhatsApp <span class="req">*</span></label><input id="c-phone" name="phone" data-label="Phone" type="tel" required autocomplete="tel" pattern="[0-9+ \\-]{{10,15}}" placeholder="+91"></div>
            <div class="field"><label for="c-company">Company name <span class="req">*</span></label><input id="c-company" name="company" data-label="Company" required autocomplete="organization"></div>
            <div class="field"><label for="c-email">Work email</label><input id="c-email" name="email" data-label="Email" type="email" autocomplete="email"></div>
            <div class="field"><label for="c-city">Delivery city <span class="req">*</span></label><input id="c-city" name="city" data-label="Delivery city" required placeholder="e.g. Gurugram"></div>
            <div class="field"><label for="c-date">Required by</label><input id="c-date" name="date" data-label="Required by" type="date"></div>
            <div class="field"><label for="c-qty">Number of boxes <span class="req">*</span></label>
              <select id="c-qty" name="qty" data-label="Boxes" required>
                <option value="">Select</option><option>25 &ndash; 50</option><option>50 &ndash; 100</option><option>100 &ndash; 200</option><option>200 &ndash; 500</option><option>500+</option>
              </select></div>
            <div class="field"><label for="c-budget">Budget per box <span class="req">*</span></label>
              <select id="c-budget" name="budget" data-label="Budget per box" required>
                <option value="">Select</option><option>Under ₹300</option><option>₹300 &ndash; ₹600</option><option>₹600 &ndash; ₹1,200</option><option>₹1,200 &ndash; ₹2,000</option><option>₹2,000+</option><option>Not sure, please suggest</option>
              </select></div>
            <div class="field span-2"><label for="c-occasion">Occasion</label>
              <select id="c-occasion" name="occasion" data-label="Occasion">
                <option value="">Select</option><option>Diwali</option><option>New Year</option><option>Holi</option><option>Raksha Bandhan</option><option>Client / dealer gifting</option><option>Employee celebration / onboarding</option><option>Wedding</option><option>Other</option>
              </select></div>
            <div class="field span-2"><label>What would you like inside the box?</label>
              <div class="chips">
                <label><input type="checkbox" name="items" data-label="Items" value="Chidawa Laddu"> Chidawa Laddu</label>
                <label><input type="checkbox" name="items" value="Malai Peda"> Malai Peda</label>
                <label><input type="checkbox" name="items" value="Kesariya Peda"> Kesariya Peda</label>
                <label><input type="checkbox" name="items" value="Kaju Katli"> Kaju Katli</label>
                <label><input type="checkbox" name="items" value="Besan Laddu"> Besan Laddu</label>
                <label><input type="checkbox" name="items" value="Soan Papdi"> Soan Papdi</label>
                <label><input type="checkbox" name="items" value="Dry Fruits"> Dry Fruits</label>
                <label><input type="checkbox" name="items" value="Namkeen"> Namkeen</label>
                <label><input type="checkbox" name="items" value="Suggest a mix"> Suggest a mix</label>
              </div></div>
            <div class="field span-2"><label for="c-brand">Branding</label>
              <select id="c-brand" name="branding" data-label="Branding">
                <option value="">Select</option><option>Greeting card with our message</option><option>Logo sticker / card</option><option>Custom branded box / sleeve</option><option>No branding needed</option>
              </select></div>
            <div class="field span-2"><label for="c-notes">Anything else?</label><textarea id="c-notes" name="notes" data-label="Notes" placeholder="Box size, sugar-free options, multi-address delivery, etc."></textarea></div>
          </div>
          <button class="btn btn--wa btn--block mt-2" type="submit">{ICON('wa')} Send enquiry on WhatsApp</button>
          <p class="form-note">WhatsApp opens with your details filled in. Just press send.</p>
          <div class="form-alt" data-gform hidden>
            <p>Prefer a form? Submit the same details on our Google Form and we&rsquo;ll call you back.</p>
            <a class="btn btn--ghost" href="#">{ICON('form')} Open Google Form</a>
          </div>
        </form>
      </div>
    </section>

    <section class="section section--alt">
      <div class="wrap">
        <div class="section-head"><span class="eyebrow">Process</span><h2>From enquiry to delivery</h2></div>
        <div class="steps">
          <div class="step"><h3>Share requirement</h3><p>Form, WhatsApp or a call: quantity, budget, city and date.</p></div>
          <div class="step"><h3>Options &amp; quote</h3><p>We suggest box combinations with photos and a clear quotation.</p></div>
          <div class="step"><h3>Confirm &amp; advance</h3><p>Approve the box and branding and pay an advance to lock your slot.</p></div>
          <div class="step"><h3>Fresh dispatch</h3><p>Sweets are made, packed and dispatched to arrive on time.</p></div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head"><span class="eyebrow">Corporate FAQs</span><h2>Good to know</h2></div>
{corp_faq_html}
      </div>
    </section>
  </main>

""" + FOOTER
write("corporate-gifting.html", corp)

# ------------------------------------------------------------------ ABOUT
credits = [
    ("besan-laddu.jpg", "Besan ke laddoo", "PJ.wikilovesfood", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Besan_ke_laddoo_Indian_festivals_hero.JPG"),
    ("kaju-katli.jpg", "Kaju katli dessert – top view", "Unknomics", "CC BY-SA 3.0", "https://commons.wikimedia.org/wiki/File:Kaju_katli_dessert_-_top_view.jpg"),
    ("soan-papdi.jpg", "Soan papdi", "Abigail Batchelder", "CC BY 2.0", "https://commons.wikimedia.org/wiki/File:Soan_sohan_papdi_India_Festive_Sweets.jpg"),
    ("ghevar.jpg", "Ghevar – Rajasthan's melting magic", "Su30solomon", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Ghevar_-_Rajasthan%27s_melting_Magic.JPG"),
    ("milk-cake.jpg", "Milk cake", "Rakhshanda Mujib", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Milk_Cake,_Kolkata.jpg"),
    ("barfi.jpg", "Barfi", "Miansari66", "Public domain", "https://commons.wikimedia.org/wiki/File:Barfi.JPG"),
    ("motichoor-laddu.jpg", "Laddu preparation for a Punjabi wedding", "Satdeep Gill", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Laddu_preparation_for_Punjabi_wedding_06.jpg"),
    ("assorted-sweets-box.jpg", "Assorted sweets box", "Nizil Shah", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Assorted_Sweets_Box_03.jpg"),
]
credit_rows = "\n".join(f'          <li>{t} by {a}, <a href="{u}" rel="nofollow noopener" target="_blank">Wikimedia Commons</a> ({l}), resized.</li>' for _, t, a, l, u in credits)

about = head(
    "About Us: Chidawa Halwais Since 1951 | Amit Misthan Bhandar, Chirawa",
    "The story of Amit Misthan Bhandar, a family of halwais in Chidawa (Chirawa), Jhunjhunu, making the town's famous peda and laddu in pure desi ghee since 1951. Three generations of experience.",
    "about.html", [crumbs_ld(("Home", "index.html"), ("About", "about.html"))],
) + header("about.html") + f"""
  <main id="main">
    <section class="page-hero">
      <div class="wrap">
        <p class="crumbs"><a href="index.html">Home</a> / About</p>
        <h1>Our Story</h1>
        {HL('हमारी कहानी: चिड़ावा के हलवाई परिवार की')}
        <p>A family sweet shop in Chidawa, making the town&rsquo;s famous peda and laddu the way our elders did.</p>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
{OWNER}
      </div>
    </section>

    <section class="section section--alt">
      <div class="wrap split">
        <div class="split-media"><img src="images/sweets/kesariya-peda.jpg" alt="Kesariya peda freshly made at Amit Misthan Bhandar, Chidawa" width="1200" height="995" loading="lazy"></div>
        <div>
          <span class="eyebrow">Our legacy</span>
          <h2>Chidawa: a town known for its peda</h2>
          <p>Ask anyone in Shekhawati about Chidawa (Chirawa) and they will mention its peda. Since <strong>1951</strong> our family has been part of that tradition, slow-cooking fresh milk into khoa, roasting it with patience and shaping every peda and laddu by hand.</p>
          <p>Our shop near Mandrela Mod, in the Shri Krishna Gaushala area of Chirawa, is run today by <strong>Suresh Halwai</strong> with his brothers <strong>Rajendra, Pradeep and Manoj Halwai</strong>. Three generations of experience, and the fourth now learning the craft.</p>
          <p>We serve families across Chirawa, Pilani, Surajgarh, Bagar and Jhunjhunu, devotees booking <strong>Sawamani</strong> for <strong>Khatu Shyam ji</strong>, <strong>Salasar Balaji</strong> and <strong>Jeen Mata</strong>, and companies in Delhi NCR who want an authentic Rajasthani gift.</p>
          <p lang="hi" class="hi-line">राजस्थान का स्वाद, 1951 से। शुद्धता की गारंटी।</p>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head"><span class="eyebrow">Our promise</span><h2>What we never compromise on</h2></div>
        <div class="grid grid--4 grid--products">
          <div class="step"><h3>Pure desi ghee{HS('शुद्ध देसी घी')}</h3><p>Every laddu and peda is made in desi ghee. No vanaspati, no palm oil.</p></div>
          <div class="step"><h3>Fresh khoa{HS('ताज़ा मावा')}</h3><p>Milk is reduced in our own kitchen for the true Chidawa taste.</p></div>
          <div class="step"><h3>Made daily{HS('रोज़ ताज़ा')}</h3><p>Small batches, made fresh each morning, with no preservatives.</p></div>
          <div class="step"><h3>Clean &amp; careful{HS('साफ़-सफ़ाई')}</h3><p>Hygienic preparation and careful packing for travel.</p></div>
        </div>
      </div>
    </section>

    <section class="section section--alt">
      <div class="wrap">
        <div class="section-head"><span class="eyebrow">What we do</span><h2>Our services</h2>{HL('हमारी सेवाएँ')}</div>
        <div class="grid grid--3 grid--products">
          <div class="step"><h3>Sawamani booking{HS('सवामणी बुकिंग')}</h3><p>About 51 kg of prasad for Khatu Shyam ji, Salasar Balaji, Jeen Mata and other temples. <a href="sawamani-prasad.html">Book now</a></p></div>
          <div class="step"><h3>Weddings &amp; functions{HS('शादी और समारोह')}</h3><p>From mithai in bulk to complete halwai service for the whole wedding party.</p></div>
          <div class="step"><h3>Corporate gift boxes{HS('कंपनी गिफ़्ट बॉक्स')}</h3><p>Festival boxes for employees and clients, delivered anywhere in India. <a href="corporate-gifting.html">Details</a></p></div>
          <div class="step"><h3>Mawa wholesale{HS('मावा के थोक विक्रेता')}</h3><p>Fresh mawa supplied in bulk to halwais, caterers and families.</p></div>
          <div class="step"><h3>Home delivery{HS('होम डिलीवरी')}</h3><p>Home delivery in Chirawa, and delivery anywhere in India. Call us to discuss.</p></div>
          <div class="step"><h3>Special orders{HS('ख़ास ऑर्डर')}</h3><p>Want something not on the menu? Book at least 24 hours in advance and we will make it for you.</p></div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap prose">
        <h2 id="photo-credits">Photo credits</h2>
        <p class="small muted">Photos of our boondi laddu, malai peda and kesariya peda are from our own shop. Some other product photos are representative images used under open licences:</p>
        <ul class="small muted">
{credit_rows}
        </ul>
      </div>
    </section>
  </main>

""" + FOOTER
write("about.html", about)

# ------------------------------------------------------------------ CONTACT
contact = head(
    "Contact & Order: Amit Misthan Bhandar, Chirawa | WhatsApp +91 63756 35619",
    "Order Chidawa laddu, peda and mithai from Amit Misthan Bhandar. WhatsApp +91 63756 35619, call +91 96940 18427 or visit us near Mandrela Mod, Chirawa, Jhunjhunu, Rajasthan. ऑर्डर के लिए कॉल करें।",
    "contact.html", [crumbs_ld(("Home", "index.html"), ("Contact", "contact.html")), BUSINESS],
) + header("contact.html") + f"""
  <main id="main">
    <section class="page-hero">
      <div class="wrap">
        <p class="crumbs"><a href="index.html">Home</a> / Contact</p>
        <h1>Order &amp; Contact</h1>
        {HL('ऑर्डर और संपर्क: WhatsApp या फ़ोन पर सीधे बात करें, सुबह 8 से रात 9 बजे तक।')}
        <p>All orders are taken personally on WhatsApp or phone. Message us anytime, and we reply during shop hours (8 AM &ndash; 9 PM).</p>
      </div>
    </section>

    <section class="section--tight">
      <div class="wrap contact-grid">
        <div class="contact-card wa">
          <div class="icon">{ICON('wa')}</div>
          <h3>WhatsApp{HS('सबसे आसान तरीका')}</h3>
          <a class="big" data-wa href="https://wa.me/916375635619">+91 63756 35619</a>
          <p>Fastest way to order. Send the sweet, quantity and date.</p>
          <a class="btn btn--wa btn--sm" data-wa href="https://wa.me/916375635619">Chat now</a>
        </div>
        <div class="contact-card">
          <div class="icon">{ICON('phone')}</div>
          <h3>Call (Orders){HS('ऑर्डर के लिए कॉल')}</h3>
          <a class="big" data-call="1" href="tel:+916375635619">+91 63756 35619</a>
          <p>For orders, prices and delivery.</p>
          <a class="btn btn--call btn--sm" data-call="1" href="tel:+916375635619">Call now</a>
        </div>
        <div class="contact-card">
          <div class="icon">{ICON('phone')}</div>
          <h3>Call (Alternate){HS('दूसरा नंबर')}</h3>
          <a class="big" data-call="2" href="tel:+919694018427">+91 96940 18427</a>
          <p>If the first line is busy.</p>
          <a class="btn btn--call btn--sm" data-call="2" href="tel:+919694018427">Call now</a>
        </div>
        <div class="contact-card">
          <div class="icon">{ICON('gift')}</div>
          <h3>Corporate / Bulk{HS('थोक ऑर्डर')}</h3>
          <span class="big">25 &ndash; 1000+ boxes</span>
          <p>Diwali, client gifting and weddings. Get a quotation.</p>
          <a class="btn btn--gold btn--sm" href="corporate-gifting.html#quote">Get a quote</a>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap corp-layout">
        <div>
          <span class="eyebrow">Quick order</span>
          <h2>Send us your order</h2>
          {HL('अपना ऑर्डर भेजें')}
          <p>Fill this in and WhatsApp opens with your order written out. Nothing is charged online; we confirm everything with you first.</p>
          <form class="form-card" data-wa-form="New Order" novalidate>
            <div class="form-grid two">
              <div class="field"><label for="o-name">Name / <span lang="hi">नाम</span> <span class="req">*</span></label><input id="o-name" name="name" data-label="Name" required autocomplete="name"></div>
              <div class="field"><label for="o-phone">Phone / <span lang="hi">फ़ोन</span> <span class="req">*</span></label><input id="o-phone" name="phone" data-label="Phone" type="tel" required autocomplete="tel" placeholder="+91"></div>
              <div class="field span-2"><label for="o-items">Sweets &amp; quantity / <span lang="hi">मिठाई और मात्रा</span> <span class="req">*</span></label><textarea id="o-items" name="items" data-label="Order" required placeholder="जैसे: 2 किलो लड्डू, 1 किलो मलाई पेड़ा"></textarea></div>
              <div class="field"><label for="o-mode">Pickup or delivery? / <span lang="hi">दुकान से लेंगे या डिलीवरी?</span></label>
                <select id="o-mode" name="mode" data-label="Pickup/Delivery"><option>Pickup from shop / दुकान से लेंगे</option><option>Delivery in Chidawa / चिड़ावा में डिलीवरी</option><option>Delivery anywhere in India / पूरे भारत में डिलीवरी</option></select></div>
              <div class="field"><label for="o-date">Date needed / <span lang="hi">कब चाहिए</span></label><input id="o-date" name="date" data-label="Date" type="date"></div>
              <div class="field span-2"><label for="o-addr">Address / <span lang="hi">पता</span> (for delivery)</label><input id="o-addr" name="address" data-label="Address" autocomplete="street-address"></div>
            </div>
            <button class="btn btn--wa btn--block mt-2" type="submit">{ICON('wa')} {BI('Send order on WhatsApp', 'WhatsApp पर ऑर्डर भेजें')}</button>
            <p class="form-note">We&rsquo;ll reply with the total and payment details (UPI / bank transfer).</p>
          </form>
        </div>
        <div>
          <span class="eyebrow">Visit the shop</span>
          <h2>Find us in Chidawa</h2>
          {HL('दुकान पर पधारें')}
          <p><strong>Amit Misthan Bhandar</strong><br>Near Mandrela Mod, Shri Krishna Gaushala Area<br>Chirawa (Chidawa), Jhunjhunu, Rajasthan 333026<br><span lang="hi">मंड्रेला मोड़ के पास, श्री कृष्ण गौशाला क्षेत्र, चिड़ावा, झुंझुनूं (राजस्थान)</span></p>
          <p><strong>Open daily:</strong> 8:00 AM &ndash; 9:00 PM</p>
          <div class="map-wrap">
            <iframe title="Map: Amit Misthan Bhandar, Chirawa" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?cid=16710652555691051217&amp;output=embed"></iframe>
          </div>
          <p class="mt-2"><a class="btn btn--ghost btn--sm" href="https://www.google.com/maps/place/amit+misthan+bhandar+chirawa/data=!4m2!3m1!1s0x3913210b196b3aab:0xe7e829f66af048d1" target="_blank" rel="noopener">{ICON('pin')} {BI('Get directions', 'रास्ता देखें')}</a></p>
        </div>
      </div>
    </section>
  </main>

""" + FOOTER
write("contact.html", contact)

# ------------------------------------------------------------------ 404 + redirects
nf = head("Page not found | Amit Misthan Bhandar", "This page doesn't exist. Explore Chidawa laddu, peda and corporate gift boxes.", "404.html", noindex=True) + header("") + f"""
  <main id="main">
    <section class="page-hero" style="padding:96px 0">
      <div class="wrap">
        <h1>Oops, this page went missing</h1>
        <p>Like the last laddu in the box. Let&rsquo;s get you back to the sweets.</p>
        <div class="btn-row mt-2" style="justify-content:center">
          <a class="btn btn--call" href="index.html">Go to Home</a>
          <a class="btn btn--wa" data-wa href="https://wa.me/916375635619">{ICON('wa')} WhatsApp Us</a>
        </div>
      </div>
    </section>
  </main>

""" + FOOTER
nf = nf.replace('href="images/', 'href="/images/').replace('src="images/', 'src="/images/').replace('href="css/', 'href="/css/').replace('src="js/', 'src="/js/').replace('use href="images', 'use href="/images')
write("404.html", nf)

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pages2.py"), encoding="utf-8").read())

for old, new in [("order.html", "contact.html")]:
    write(old, f"""<!DOCTYPE html>
<html lang="en-IN"><head><meta charset="UTF-8"><title>Moved | {NAME}</title>
<meta name="robots" content="noindex, follow"><link rel="canonical" href="{BASE}{new}">
<meta http-equiv="refresh" content="0; url={new}"></head>
<body><p>This page has moved to <a href="{new}">{new}</a>.</p></body></html>
""")

pages = [("", "1.0", "weekly"), ("corporate-gifting.html", "0.9", "weekly"), ("menu.html", "0.8", "weekly"), ("sawamani-prasad.html", "0.9", "weekly"), ("gallery.html", "0.6", "monthly"), ("new-year.html", "0.8", "weekly"), ("contact.html", "0.7", "monthly"), ("about.html", "0.6", "monthly")]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f"  <url><loc>{BASE}{p}</loc><lastmod>{TODAY}</lastmod><changefreq>{c}</changefreq><priority>{pr}</priority></url>\n" for p, pr, c in pages) + "</urlset>\n"
write("sitemap.xml", sm)
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")
write("CNAME", "ambsweets.com\n")
