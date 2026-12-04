# Extra pages, exec'd inside build.py (shares its globals)

# ------------------------------------------------------------------ SAWAMANI
saw_faqs = [
    ("What is Sawamani?", "Sawamani (सवा मन) is an offering of about 51 kg of prasad, traditionally made when a mannat (wish) is fulfilled. It is offered at temples like Khatu Shyam ji, Salasar Balaji and Jeen Mata and then distributed among devotees."),
    ("सवामणी में कितना प्रसाद होता है?", "परंपरा के अनुसार सवामणी लगभग 51 किलो (सवा मन) प्रसाद की होती है। आप ज़रूरत के हिसाब से आधी सवामणी या अपनी मात्रा भी बुक कर सकते हैं।"),
    ("Which prasad can I choose?", "Most devotees choose boondi laddu, besan laddu or mawa peda, or a mix. If your family or the temple follows a particular tradition, tell us and we will prepare it accordingly."),
    ("How early should I book?", "Please book at least 2&ndash;3 days in advance. For festival dates, such as the Phalgun mela at Khatu Shyam ji, Hanuman Jayanti at Salasar or Navratri at Jeen Mata, book a week or more ahead."),
    ("Can you deliver to the temple?", "Yes. You can collect it from our shop in Chidawa, or we can deliver to Khatu, Salasar, Jeen Mata or anywhere in India. Call us to discuss the date and delivery."),
    ("क्या आप सवामणी मंदिर तक पहुँचा सकते हैं?", "हाँ। आप चिड़ावा दुकान से ले जा सकते हैं, या हम खाटू, सालासर, जीण माता या भारत में कहीं भी डिलीवरी कर सकते हैं। तारीख और डिलीवरी के लिए फ़ोन पर बात कर लें।"),
    ("What does Sawamani cost?", "The price depends on the prasad you choose and the current rates of ghee and mawa. Message us on WhatsApp for today&rsquo;s rate."),
]
saw_faq_html, saw_faq_ld = faq_block(saw_faqs)

def temple(en, hi, place, text):
    return f"""          <div class="step temple-card"><h3>{en}{HS(hi)}</h3><p class="small muted">{place}</p><p>{text}</p>
            <a class="btn btn--wa btn--sm" data-wa="राम राम जी! मुझे {hi} के लिए सवामणी बुक करनी है। तारीख: __" href="https://wa.me/916375635619">{ICON('wa')} {BI('Book for ' + en, 'बुक करें')}</a></div>"""

saw = head(
    "Sawamani Booking for Khatu Shyam, Salasar Balaji & Jeen Mata | 51 kg Prasad – Amit Misthan Bhandar",
    "Book Sawamani (51 kg prasad) for Khatu Shyam ji, Salasar Balaji and Jeen Mata from Amit Misthan Bhandar, Chidawa. Desi ghee laddu & mawa peda, made fresh since 1951. सवामणी बुकिंग: WhatsApp +91 63756 35619.",
    "sawamani-prasad.html",
    [crumbs_ld(("Home", "index.html"), ("Sawamani Booking", "sawamani-prasad.html")),
     {"@context": "https://schema.org", "@type": "Service", "serviceType": "Sawamani prasad booking (51 kg)", "name": "Sawamani Prasad Booking",
      "provider": {"@id": BASE + "#business"}, "areaServed": ["Khatu Shyam ji", "Salasar Balaji", "Jeen Mata", "Chirawa", "Jhunjhunu", "Sikar", "Churu"],
      "url": BASE + "sawamani-prasad.html"},
     saw_faq_ld],
) + header("sawamani-prasad.html") + f"""
  <main id="main">
    <section class="hero">
      <div class="wrap">
        <div class="hero-copy">
          <span class="eyebrow">Sawamani prasad booking</span>
          <h1>Sawamani for <em>Khatu Shyam ji, Salasar Balaji &amp; Jeen Mata</em></h1>
          {HL('सवामणी बुकिंग: शुद्ध देसी घी में, 1951 से चिड़ावा के हलवाई')}
          <p class="lead">When your mannat is fulfilled, offer Sawamani: about <strong>51 kg of prasad</strong> (सवा मन), made fresh in pure desi ghee by Chidawa halwais since 1951. Tell us the temple and the date, and we will take care of the rest.</p>
          <div class="btn-row">
            <a class="btn btn--gold" href="#book">{ICON('form')} {BI('Book Sawamani', 'सवामणी बुक करें')}</a>
            <a class="btn btn--wa" data-wa="राम राम जी! मुझे सवामणी बुक करनी है। मंदिर: __ , तारीख: __" href="https://wa.me/916375635619">{ICON('wa')} WhatsApp</a>
            <a class="btn btn--call" data-call="1" href="tel:+916375635619">{ICON('phone')} {BI('Call', 'कॉल करें')}</a>
          </div>
        </div>
        <div class="hero-visual">
          <div class="main"><img src="images/sweets/chidawa-boondi-laddu.jpg" alt="Desi ghee boondi laddu prasad for Sawamani" width="930" height="1200" fetchpriority="high"></div>
          <div class="float float--a"><img src="images/sweets/besan-laddu.jpg" alt="Besan laddu prasad" width="1200" height="800" loading="lazy"></div>
          <div class="stamp"><span>सवा मन</span><strong>51 kg</strong></div>
        </div>
      </div>
    </section>

    <section class="section section--alt">
      <div class="wrap">
        <div class="section-head">
          <span class="eyebrow">Temples we prepare Sawamani for</span>
          <h2>Our devotees&rsquo; favourite dhams</h2>
          {HL('खाटू श्याम जी, सालासर बालाजी, जीण माता और अन्य मंदिर')}
        </div>
        <div class="grid grid--3">
{temple("Khatu Shyam ji", "खाटू श्याम जी", "Khatu, Sikar", "Hare ka Sahara. Sawamani for Baba Shyam, prepared fresh for your date, including Phalgun mela bookings.")}
{temple("Salasar Balaji", "सालासर बालाजी", "Salasar, Churu", "Sawamani for Balaji Maharaj when your mannat is fulfilled. Laddu and peda in pure desi ghee.")}
{temple("Jeen Mata", "जीण माता", "Jeen Mata, Sikar", "Prasad for Mata Rani, for Navratri or your family&rsquo;s mannat. Tell us your tradition and we prepare accordingly.")}
        </div>
        <p class="center mt-2 muted">Booking for another temple, a jagran or a family pooja? We prepare Sawamani for those too.</p>
      </div>
    </section>

    <section class="section">
      <div class="wrap split">
        <div>
          <span class="eyebrow">What is Sawamani?</span>
          <h2>A promise, kept with prasad</h2>
          <p>Sawamani comes from <em>sawa man</em>, one and a quarter maund, which is about 51 kg. When a devotee&rsquo;s wish comes true, the family offers this much prasad at the temple and distributes it to everyone present.</p>
          <p lang="hi">सवामणी यानी सवा मन, लगभग 51 किलो प्रसाद। मन्नत पूरी होने पर भक्त मंदिर में सवामणी चढ़ाते हैं और प्रसाद सबमें बाँटते हैं। हम 1951 से चिड़ावा में शुद्ध देसी घी से सवामणी तैयार कर रहे हैं।</p>
          <h3 class="mt-2">Prasad options {HS('प्रसाद के विकल्प')}</h3>
          <ul class="checklist">
            <li><strong>Boondi laddu</strong> <span lang="hi">(बूंदी लड्डू)</span>: the most popular choice</li>
            <li><strong>Besan laddu</strong> <span lang="hi">(बेसन लड्डू)</span></li>
            <li><strong>Mawa peda</strong> <span lang="hi">(मावा पेड़ा)</span>: Chidawa&rsquo;s speciality</li>
            <li><strong>Mixed</strong>, or as per your family&rsquo;s tradition: just ask</li>
          </ul>
        </div>
        <div class="split-media"><img src="images/sweets/motichoor-laddu.jpg" alt="Laddu prasad being prepared in bulk for Sawamani" width="1200" height="801" loading="lazy"></div>
      </div>
    </section>

    <section class="section section--alt">
      <div class="wrap">
        <div class="section-head"><span class="eyebrow">How booking works</span><h2>Book in four simple steps</h2>{HL('सवामणी बुकिंग कैसे करें')}</div>
        <div class="steps">
          <div class="step"><h3>Tell us{HS('बताइए')}</h3><p>Temple, date, prasad and quantity, by form, WhatsApp or a call.</p></div>
          <div class="step"><h3>Confirm{HS('पक्का करें')}</h3><p>We confirm the rate. A small advance books your date.</p></div>
          <div class="step"><h3>Fresh preparation{HS('ताज़ा तैयारी')}</h3><p>Made in pure desi ghee just before your date, never from old stock.</p></div>
          <div class="step"><h3>Pickup or delivery{HS('ले जाएँ या डिलीवरी')}</h3><p>Collect it from Chidawa, packed for the journey, or we deliver to the temple or anywhere in India.</p></div>
        </div>
      </div>
    </section>

    <section class="section" id="book">
      <div class="wrap corp-layout">
        <div class="sticky">
          <span class="eyebrow">Book now</span>
          <h2>Book your Sawamani</h2>
          {HL('अपनी सवामणी बुक करें')}
          <p>Fill in the details and WhatsApp opens with your booking ready to send. We call back to confirm.</p>
          <p lang="hi">फ़ॉर्म भरें, WhatsApp पर बुकिंग अपने आप लिख जाएगी। बस भेज दीजिए, हम कॉल करके पक्का करेंगे।</p>
          <div class="btn-row">
            <a class="btn btn--call" data-call="1" href="tel:+916375635619">{ICON('phone')} +91 63756 35619</a>
            <a class="btn btn--ghost" data-call="2" href="tel:+919694018427">{ICON('phone')} +91 96940 18427</a>
          </div>
        </div>
        <form class="form-card" data-wa-form="सवामणी बुकिंग / Sawamani Booking" novalidate>
          <div class="form-grid two">
            <div class="field"><label for="s-name">Name / <span lang="hi">नाम</span> <span class="req">*</span></label><input id="s-name" name="name" data-label="Name" required autocomplete="name"></div>
            <div class="field"><label for="s-phone">Phone / <span lang="hi">फ़ोन</span> <span class="req">*</span></label><input id="s-phone" name="phone" data-label="Phone" type="tel" required autocomplete="tel" placeholder="+91"></div>
            <div class="field"><label for="s-temple">Temple / <span lang="hi">मंदिर</span> <span class="req">*</span></label>
              <select id="s-temple" name="temple" data-label="Temple" required>
                <option value="">Select / चुनें</option><option>Khatu Shyam ji / खाटू श्याम जी</option><option>Salasar Balaji / सालासर बालाजी</option><option>Jeen Mata / जीण माता</option><option>Other / अन्य</option>
              </select></div>
            <div class="field"><label for="s-date">Date / <span lang="hi">तारीख</span> <span class="req">*</span></label><input id="s-date" name="date" data-label="Date" type="date" required></div>
            <div class="field"><label for="s-prasad">Prasad / <span lang="hi">प्रसाद</span></label>
              <select id="s-prasad" name="prasad" data-label="Prasad">
                <option>Boondi laddu / बूंदी लड्डू</option><option>Besan laddu / बेसन लड्डू</option><option>Mawa peda / मावा पेड़ा</option><option>Mixed / मिक्स</option><option>Other, will discuss / बात करेंगे</option>
              </select></div>
            <div class="field"><label for="s-qty">Quantity / <span lang="hi">मात्रा</span></label>
              <select id="s-qty" name="qty" data-label="Quantity">
                <option>Full Sawamani ~51 kg / पूरी सवामणी</option><option>Half ~25 kg / आधी सवामणी</option><option>Other quantity / अन्य मात्रा</option>
              </select></div>
            <div class="field span-2"><label for="s-mode">Pickup or delivery? / <span lang="hi">दुकान से लेंगे या डिलीवरी?</span></label>
              <select id="s-mode" name="mode" data-label="Pickup/Delivery">
                <option>Pickup from shop in Chidawa / चिड़ावा दुकान से</option><option>Deliver to temple / मंदिर तक डिलीवरी</option><option>Deliver elsewhere in India / भारत में कहीं भी</option>
              </select></div>
            <div class="field span-2"><label for="s-notes">Notes / <span lang="hi">कुछ और?</span></label><textarea id="s-notes" name="notes" data-label="Notes" placeholder="जैसे: डिब्बों में पैकिंग, जागरण के लिए, आदि"></textarea></div>
          </div>
          <button class="btn btn--wa btn--block mt-2" type="submit">{ICON('wa')} {BI('Send booking on WhatsApp', 'WhatsApp पर बुकिंग भेजें')}</button>
          <p class="form-note">Nothing is charged online. We confirm everything with you on call.</p>
        </form>
      </div>
    </section>

    <section class="section section--alt">
      <div class="wrap">
        <div class="section-head"><span class="eyebrow">Questions</span><h2>Sawamani FAQs</h2>{HL('सवामणी से जुड़े सवाल')}</div>
{saw_faq_html}
      </div>
    </section>
  </main>

""" + FOOTER
write("sawamani-prasad.html", saw)

# ------------------------------------------------------------------ GALLERY
# Add videos here: (file in videos/, poster image in videos/, title)
VIDEOS = []

photos = [
    ("sweets/chidawa-boondi-laddu.jpg", "Chidawa boondi laddu, fresh from our shop"),
    ("sweets/chidawa-malai-peda.jpg", "Malai peda, Chidawa style"),
    ("sweets/kesariya-peda.jpg", "Kesariya peda"),
    ("sweets/besan-laddu.jpg", "Besan laddu"),
    ("sweets/motichoor-laddu.jpg", "Laddu being prepared in bulk"),
    ("sweets/kaju-katli.jpg", "Kaju katli"),
    ("sweets/milk-cake.jpg", "Milk cake"),
    ("sweets/soan-papdi.jpg", "Soan papdi"),
    ("sweets/barfi.jpg", "Milk barfi"),
    ("sweets/ghevar.jpg", "Ghevar"),
    ("gallery/assorted-sweets-box.jpg", "Assorted gift box"),
]
photo_html = "\n".join(
    f'          <figure><a href="images/{f}" data-lightbox aria-label="View larger: {c}"><img src="images/{f}" alt="{c}, Amit Misthan Bhandar Chidawa" loading="lazy" width="600" height="600"></a><figcaption>{c}</figcaption></figure>'
    for f, c in photos)

if VIDEOS:
    vids = "\n".join(
        f'''          <figure class="video-card"><video controls playsinline preload="none" poster="videos/{p}"><source src="videos/{v}" type="video/mp4"></video><figcaption>{t}</figcaption></figure>'''
        for v, p, t in VIDEOS)
    video_section = f"""
    <section class="section section--alt" id="videos">
      <div class="wrap">
        <div class="section-head"><span class="eyebrow">Videos</span><h2>Sweets in the making</h2>{HL('हमारी रसोई से: मिठाई बनते हुए देखिए')}</div>
        <div class="video-grid">
{vids}
        </div>
      </div>
    </section>"""
else:
    video_section = ""

gallery = head(
    "Gallery: Laddu, Peda & Sweets Being Made in Chidawa | Amit Misthan Bhandar",
    "Photos and videos from Amit Misthan Bhandar, Chidawa: fresh desi ghee laddu, malai peda, kaju katli, bulk Sawamani and wedding orders being prepared. Since 1951.",
    "gallery.html", [crumbs_ld(("Home", "index.html"), ("Gallery", "gallery.html"))],
) + header("gallery.html") + f"""
  <main id="main">
    <section class="page-hero">
      <div class="wrap">
        <p class="crumbs"><a href="index.html">Home</a> / Gallery</p>
        <h1>Gallery</h1>
        {HL('हमारी मिठाइयाँ और रसोई की झलक')}
        <p>A look at our sweets and our kitchen, from everyday boxes to bulk Sawamani and wedding orders.</p>
      </div>
    </section>
{video_section}
    <section class="section--tight">
      <div class="wrap">
        <div class="gallery">
{photo_html}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="ig-band">
          <div>
            <span class="eyebrow">Follow us on Instagram</span>
            <h2>Watch the sweets being made</h2>
            {HL('रोज़ की ताज़ा मिठाइयाँ और बड़े ऑर्डर की तैयारी देखें')}
            <p>Short videos of bulk laddu-making, Sawamani preparation and fresh batches from our bhatti.</p>
          </div>
          <a class="btn btn--ig" href="{INSTAGRAM}" target="_blank" rel="noopener">{ICON('ig')} @ambsweets_chirawa_wala</a>
        </div>
      </div>
    </section>
  </main>

  <dialog class="lightbox" aria-label="Photo viewer"><button class="lightbox-close" aria-label="Close">&times;</button><img alt=""></dialog>
""" + FOOTER
write("gallery.html", gallery)

# ------------------------------------------------------------------ NEW YEAR (seasonal landing page for ads)
ny = head(
    "New Year 2027 Sweets: Sawamani, Corporate Gift Boxes & Wholesale | Amit Misthan Bhandar",
    "New Year 2027 from Chidawa: Sawamani (51 kg prasad) for Khatu Shyam ji, Salasar & Jeen Mata, corporate gift boxes, and wholesale peda, laddu & namkeen for shops. Delivery across India. WhatsApp 63756 35619.",
    "new-year.html",
    [crumbs_ld(("Home", "index.html"), ("New Year 2027", "new-year.html"))],
) + header("") + f"""
  <main id="main">
    <section class="hero">
      <div class="wrap">
        <div class="hero-copy">
          <span class="eyebrow">New Year 2027 &middot; नया साल</span>
          <h1>Start the New Year with <em>Chidawa&rsquo;s sweets</em></h1>
          {HL('चिड़ावा की मिठाई से नए साल की शुरुआत: सवामणी, गिफ़्ट बॉक्स और थोक ऑर्डर')}
          <p class="lead">New Year is one of the busiest weeks at Khatu Shyam ji and Salasar Balaji, and the time companies thank their teams. Book early: our slots for the last week of December fill quickly.</p>
          <div class="btn-row">
            <a class="btn btn--wa" data-wa="राम राम जी! नए साल के लिए ऑर्डर करना है।" href="https://wa.me/916375635619">{ICON('wa')} {BI('WhatsApp to book', 'WhatsApp पर बुक करें')}</a>
            <a class="btn btn--call" data-call="1" href="tel:+916375635619">{ICON('phone')} {BI('Call 63756 35619', 'अभी कॉल करें')}</a>
          </div>
          <p class="hero-note">Bulk and corporate orders: please book by <strong>24 December</strong> for delivery before 1 January.</p>
        </div>
        <div class="hero-visual">
          <div class="main"><img src="images/sweets/chidawa-boondi-laddu.jpg" alt="Chidawa boondi laddu for New Year" width="930" height="1200" fetchpriority="high"></div>
          <div class="float float--a"><img src="images/gallery/assorted-sweets-box.jpg" alt="New Year gift box" width="1280" height="964" loading="lazy"></div>
          <div class="stamp"><span>Since</span><strong>1951</strong></div>
        </div>
      </div>
    </section>

    <section class="section section--alt">
      <div class="wrap">
        <div class="section-head"><span class="eyebrow">Choose what you need</span><h2>Three ways to celebrate</h2>{HL('आपके लिए क्या है?')}</div>
        <div class="grid grid--3">
          <div class="box-card"><h3>Sawamani for New Year{HS('नए साल की सवामणी')}</h3>
            <p class="muted">51 kg of prasad in pure desi ghee for Khatu Shyam ji, Salasar Balaji or Jeen Mata. Also for jagrans and Shyam mandal kirtans.</p>
            <ul><li>Boondi laddu, besan laddu or mawa peda</li><li>Pickup in Chidawa or delivery</li><li lang="hi">मंडल और जागरण के लिए भी</li></ul>
            <a class="btn btn--gold btn--block" href="sawamani-prasad.html#book">{BI('Book Sawamani', 'सवामणी बुक करें')}</a></div>
          <div class="box-card featured"><h3>Corporate New Year boxes{HS('कंपनी गिफ़्ट बॉक्स')}</h3>
            <p class="muted">Thank your staff and clients with authentic Chidawa sweets and your company card inside.</p>
            <ul><li>25 to 1,000+ boxes</li><li>Budgets from about ₹300 a box</li><li>Delivered anywhere in India</li></ul>
            <a class="btn btn--call btn--block" href="corporate-gifting.html#quote">Get a corporate quote</a></div>
          <div class="box-card"><h3>Wholesale for shops{HS('दुकानदारों के लिए थोक रेट')}</h3>
            <p class="muted">Sweet shops, prasad shops and caterers on the Jaipur and Delhi routes: stock Chidawa&rsquo;s famous peda and laddu.</p>
            <ul><li>Mawa peda, desi ghee laddu, namkeen</li><li>Regular supply on the Jaipur &amp; Delhi routes</li><li>Samples available</li></ul>
            <a class="btn btn--wa btn--block" data-wa="राम राम जी! हम दुकानदार हैं, थोक रेट लिस्ट भेजिए। शहर: __" href="https://wa.me/916375635619">{BI('Ask wholesale rates', 'थोक रेट पूछें')}</a></div>
        </div>
      </div>
    </section>

    <section class="section section--dark cta-band">
      <div class="wrap">
        <h2>Book before the rush</h2>
        {HL('भीड़ से पहले बुक करें। एक मैसेज काफ़ी है।')}
        <div class="btn-row">
          <a class="btn btn--wa" data-wa="राम राम जी! नए साल के लिए ऑर्डर करना है।" href="https://wa.me/916375635619">{ICON('wa')} WhatsApp 63756 35619</a>
          <a class="btn btn--light" data-call="2" href="tel:+919694018427">{ICON('phone')} Call 96940 18427</a>
        </div>
      </div>
    </section>
  </main>

""" + FOOTER
write("new-year.html", ny)
