#!/usr/bin/env python3
"""Builds the product campaign pages of pixorik.com.

Each product we have built gets its own landing page at /<slug>/index.html,
made from the one template below, so all pages stay consistent.

Edit the PAGES list (copy) and run:   python3 tools/build_campaigns.py
Prices and the WhatsApp number are NOT here: they live in assets/site-config.js
and are filled in on the visitor's device (INR in India, GBP in the UK, USD elsewhere).
"""
import json
from html import escape
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://pixorik.com"
OG_IMAGE = {  # 1200x630 share cards in assets/og/
    "salon-booking-website": "salon", "hair-salon-deposit-booking": "hair-salon",
    "dental-clinic-website": "dental", "skin-clinic-website": "skin",
    "restaurant-website": "restaurant", "turf-booking-website": "turf",
}
PORTAL_SIZE = {"tch.webp": (822, 513)}  # every other portal screenshot is 960x600
FORM_KEY = "8918f144-dcab-4cf5-a851-1bbaf1717746"  # same Web3Forms key as the home page

PAGES = [
    {
        "slug": "salon-booking-website",
        "acc": "#C2417A", "acc_soft": "#FBE7F0",
        "title": "Salon booking website | Pixorik",
        "desc": "A booking website for your salon: clients pick a service and a time online, you get every booking on WhatsApp and email. Designed in your brand by Pixorik.",
        "eyebrow": "Booking websites for salons and beauty parlours",
        "h1": 'Fill your chairs <span class="acc">while you work.</span>',
        "lead": "Your clients pick a service, choose a time and book in under a minute, day or night. You stop answering the phone mid-facial, and every booking lands on WhatsApp, email and your own dashboard.",
        "noun": "salon",
        "product": "Bloom Makeovers", "where": "Ladies' salon · Lucknow, India", "live": True,
        "url": "https://bloom-makeovers.web.app/", "display": "bloom-makeovers.web.app", "img": "bloom.webp",
        "img_alt": "Bloom Makeovers salon website with Book your glow button",
        "pains": [
            ("“Didi, kal 4 baje slot hai?”", "The phone rings while your hands are full, and half the enquiries come at midnight on Instagram.", "Clients see open slots and book themselves, 24x7."),
            ("Empty chairs on weekdays", "Saturdays overflow, but Tuesday afternoons stay quiet and nobody knows about your offers.", "Combo offers and packages sit right next to the Book button."),
            ("Clients forget, or don't show", "A booking written in a diary is easy to forget, for you and for them.", "Every booking is confirmed on WhatsApp and email."),
        ],
        "features": [
            ("Online booking", "Clients choose a service, a stylist if you like, a date and a time. Pay at the salon, so there is nothing to set up for payments."),
            ("WhatsApp and email confirmations", "You and your client both get the booking details instantly, so nothing slips."),
            ("Owner dashboard", "See today's and upcoming bookings on your phone, and confirm or cancel in a tap."),
            ("Services, prices and combos", "Your full menu with prices, plus festive and bridal combos that sell themselves."),
            ("Google reviews and Instagram", "Your best reviews and your Instagram looks on the page, so new clients trust you before they visit."),
            ("Your brand, your domain", "Your colours, your photos, your name. It looks like your salon, not a template."),
        ],
        "who": "Ladies' salons, unisex salons, bridal studios, nail and lash bars, spas.",
        "faq": [
            ("Do my clients need to pay online?", "No. On this setup clients book online and pay at the salon. If you want advance payment or a deposit, we can add online payments."),
        ],
        "related": ["hair-salon-deposit-booking", "skin-clinic-website"],
    },
    {
        "slug": "hair-salon-deposit-booking",
        "acc": "#B4572B", "acc_soft": "#F8E9E0",
        "title": "Hair salon website with deposit booking | Pixorik",
        "desc": "A hair salon website where clients book and pay a deposit that holds the chair, with a product shop and a courses page. Built by Pixorik.",
        "eyebrow": "Websites for hair salons and barbers",
        "h1": 'No-shows <span class="acc">cost you nothing.</span>',
        "lead": "Clients book online and leave a small deposit that holds the chair and comes off their bill. Add a shop for the products you already sell and a page for your courses, all in one place.",
        "noun": "salon",
        "product": "Coal and Curls", "where": "Hair salon · London (demo build)", "live": False,
        "url": "https://pixorik-booking.web.app/?site=coal-and-curls", "display": "pixorik-booking.web.app", "img": "coal.webp",
        "img_alt": "Coal and Curls hair salon website with Book an appointment button",
        "pains": [
            ("A no-show is a lost hour", "Someone books a two-hour colour, doesn't turn up and doesn't answer the phone.", "A deposit holds the chair and comes off the total."),
            ("Products only sell in the chair", "Clients love what you use on them, then buy it somewhere else online.", "A shop for your hair and care range, open 24x7."),
            ("Booking lives in five places", "Instagram DMs, texts, calls and a paper diary, and you're the one keeping them in sync.", "One booking system and one dashboard."),
        ],
        "features": [
            ("Deposit booking with Stripe", "Clients pay a deposit when they book. It holds the slot and is taken off the final bill."),
            ("Stylists and services", "Every service shows its price and time, and clients can pick their stylist."),
            ("Product shop", "Sell your hair and care range online, with photos, prices and checkout."),
            ("Courses page", "Promote your training courses and take enquiries or bookings for them."),
            ("Email confirmations", "Clients get a confirmation straight away, and you see every booking in your dashboard."),
            ("Your brand, your domain", "Built around your photos, colours and tone, on your own web address."),
        ],
        "who": "Hair salons, barbers, colour specialists, academies that also run a salon floor.",
        "faq": [
            ("Is Coal and Curls a real salon?", "No. Coal and Curls is a demo we built to show the full booking and deposit flow. Your site uses your name, photos and prices."),
            ("How do deposits work?", "Payments go through Stripe into your own account. You decide the deposit amount per service and your cancellation rules."),
        ],
        "related": ["salon-booking-website", "skin-clinic-website"],
    },
    {
        "slug": "dental-clinic-website",
        "acc": "#0F8B8D", "acc_soft": "#DFF3F2",
        "title": "Dental clinic booking website | Pixorik",
        "desc": "A dental clinic website where patients book a visit online, see every price and time up front, hold the slot with a small deposit and get a reminder.",
        "eyebrow": "Booking websites for dental clinics",
        "h1": 'Patients book <span class="acc">without calling.</span>',
        "lead": "New patients see your treatments, prices and team, pick a time that suits them and confirm it online. Your front desk spends less time on the phone and more time with the patients in the room.",
        "noun": "clinic",
        "product": "Molara Dental Care", "where": "Dental clinic · Austin (demo build)", "live": False,
        "url": "https://molara-booking.web.app/", "display": "molara-booking.web.app", "img": "molara.webp",
        "img_alt": "Molara Dental Care website with Book a visit button",
        "pains": [
            ("The phone never stops", "Your front desk juggles calls, walk-ins and patients at the counter, and misses some of each.", "Patients book themselves online, any time."),
            ("Empty slots from no-shows", "A missed cleaning is an hour of a hygienist's time with nothing to show for it.", "A small deposit and a reminder before the visit."),
            ("“How much will it cost?”", "Patients hesitate to book when they can't see prices or what a visit involves.", "Every treatment shows its price and length up front."),
        ],
        "features": [
            ("Visit booking", "Patients pick a treatment, a dentist and a time. You stay in control of which slots are open."),
            ("Deposits", "A small deposit holds the appointment, so patients are far more likely to turn up."),
            ("Reminders", "Patients get a confirmation and a reminder before their visit."),
            ("Clear prices and times", "Every service shows what it costs and how long it takes."),
            ("Team profiles", "Introduce your dentists and hygienists, so patients know who they will see."),
            ("Shop", "Sell aftercare and whitening products to your patients online."),
        ],
        "who": "Dental clinics, orthodontists, cosmetic dentistry, multi-chair practices.",
        "faq": [
            ("Is Molara a real clinic?", "No. Molara Dental Care is a demo we built to show the booking flow. Your site uses your clinic's name, team and prices."),
        ],
        "related": ["skin-clinic-website", "salon-booking-website"],
    },
    {
        "slug": "skin-clinic-website",
        "acc": "#8B4BB8", "acc_soft": "#F1E7F8",
        "title": "Skin clinic booking website | Pixorik",
        "desc": "A skin clinic website where clients pick a treatment and specialist, pay a deposit and the room is held. Includes a skincare shop and results page.",
        "eyebrow": "Booking websites for skin and aesthetics clinics",
        "h1": 'Turn browsers into <span class="acc">booked treatments.</span>',
        "lead": "Clients compare treatments, see real results, choose their specialist and book with a deposit that holds the room. Your skincare range sells online between visits.",
        "noun": "clinic",
        "product": "Dermelle Skin Clinic", "where": "Skin clinic · Miami (demo build)", "live": False,
        "url": "https://dermelle-booking.web.app/", "display": "dermelle-booking.web.app", "img": "dermelle.webp",
        "img_alt": "Dermelle Skin Clinic website with Book an appointment button",
        "pains": [
            ("Lots of questions, few bookings", "People DM you about every treatment, then go quiet before they book.", "Treatments, prices and results on one page, with a Book button."),
            ("Rooms booked, clients missing", "A no-show on a laser or peel slot wastes a room, a specialist and the consumables.", "A deposit holds the room."),
            ("Skincare sells only at the counter", "Clients run out of their routine and reorder somewhere else.", "A skincare shop, open between visits."),
        ],
        "features": [
            ("Treatment booking", "Clients pick a treatment and a time, with every price and duration shown."),
            ("Specialists", "Let clients choose their specialist, with a short profile for each."),
            ("Deposits", "A deposit holds the room and comes off the treatment price."),
            ("Results page", "Show before-and-after results and what each treatment involves."),
            ("Skincare shop", "Sell your skincare range online with photos and checkout."),
            ("Your brand, your domain", "A calm, premium look in your colours, on your own web address."),
        ],
        "who": "Skin clinics, dermatology practices, aesthetics and laser clinics, med spas.",
        "faq": [
            ("Is Dermelle a real clinic?", "No. Dermelle Skin Clinic is a demo we built to show the booking flow. Your site uses your clinic's name, specialists, results and prices."),
        ],
        "related": ["dental-clinic-website", "salon-booking-website"],
    },
    {
        "slug": "restaurant-website",
        "acc": "#9A3B1C", "acc_soft": "#F7E6DE",
        "title": "Restaurant and lounge website with table reservations | Pixorik",
        "desc": "A restaurant and lounge website with a menu showcase, table reservations and party bookings for birthdays and celebrations. Built by Pixorik.",
        "eyebrow": "Websites for restaurants, cafés and lounges",
        "h1": 'A menu that makes them <span class="acc">book a table.</span>',
        "lead": "Show off your dishes the way they deserve, then let guests reserve a table or plan a birthday party in a few taps. Fewer calls at the busiest hour, more covers on the quiet nights.",
        "noun": "restaurant",
        "product": "The Concept Headquarters", "where": "Rooftop lounge · Lucknow, India", "live": True,
        "url": "https://theconceptheadquarters.in/", "display": "theconceptheadquarters.in", "img": "tch.webp",
        "img_alt": "The Concept Headquarters website with a turning table of dishes",
        "pains": [
            ("Calls during the dinner rush", "The phone rings for table bookings exactly when your staff are busiest.", "Guests reserve a table online."),
            ("A blurry PDF menu", "Guests decide where to eat from photos, and a scanned menu doesn't sell your food.", "A menu showcase that makes dishes look as good as they taste."),
            ("Party enquiries get lost", "Birthday and celebration enquiries come by DM and call, and some never get a reply.", "A party booking form with guest count, date and occasion."),
        ],
        "features": [
            ("Menu showcase", "Your signature dishes with photos, prices and descriptions, in a showcase guests enjoy scrolling."),
            ("Table reservations", "Guests pick a date, time and party size and send a reservation in seconds."),
            ("Party and event bookings", "Birthdays, anniversaries and corporate dinners, with the details you need up front."),
            ("Location and timings", "Map, opening hours and contact details, easy to find on a phone."),
            ("Gallery", "Your space, your food and your crowd, so guests know the vibe before they arrive."),
            ("Your brand, your domain", "Designed around your interiors and identity, on your own web address."),
        ],
        "who": "Restaurants, cafés, rooftop lounges, bars, cloud kitchens with dine-in.",
        "faq": [
            ("Can guests order food online?", "This setup focuses on reservations and party bookings. If you want online ordering or pre-orders, tell us and we will scope it."),
        ],
        "related": ["turf-booking-website", "salon-booking-website"],
    },
    {
        "slug": "turf-booking-website",
        "acc": "#1E8C3A", "acc_soft": "#E2F4E6",
        "title": "Turf and sports venue slot booking website | Pixorik",
        "desc": "A slot booking website for box cricket turfs and sports venues: live availability, hourly slots, peak and off-peak rates and an owner login.",
        "eyebrow": "Slot booking websites for turfs and sports venues",
        "h1": 'Every slot booked, <span class="acc">no WhatsApp chaos.</span>',
        "lead": "Players see which hours are free, pick their slots and book online. Peak and off-peak rates apply on their own, and you see every booking from your owner login.",
        "noun": "venue",
        "product": "Dynamic Sports Hub", "where": "Box cricket turf · Sitapur, India", "live": True,
        "url": "https://dynamic-sports-hub.web.app/", "display": "dynamic-sports-hub.web.app", "img": "dsh.webp",
        "img_alt": "Dynamic Sports Hub turf website with Book a slot button",
        "pains": [
            ("“Bhai, 8 baje khali hai?”", "Your WhatsApp fills up with the same question every evening.", "Live availability, so players check for themselves."),
            ("Double bookings", "Two teams turn up for the same hour because the booking was in two chats.", "One booking system, one slot, one team."),
            ("Rates explained again and again", "Weekend, evening and late-night rates confuse people and slow bookings down.", "Peak and off-peak prices shown on every slot."),
        ],
        "features": [
            ("Hourly slot booking", "Players pick a date and one or more hourly slots and book online."),
            ("Live availability", "Booked slots disappear instantly, so there are no double bookings."),
            ("Peak and off-peak rates", "Different prices for evenings, weekends or late nights, applied automatically."),
            ("Owner login", "See and manage all bookings from your phone."),
            ("Rules and photos", "Turf rules, facilities and photos, so players know what to expect."),
            ("Your brand, your domain", "Your venue's name and look, on your own web address."),
        ],
        "who": "Box cricket and football turfs, badminton and pickleball courts, gaming zones.",
        "faq": [
            ("Can players pay online?", "This setup takes bookings online and payment at the venue. If you want players to pay or leave an advance online, we can add online payments."),
        ],
        "related": ["restaurant-website", "salon-booking-website"],
    },
]

COMMON_FAQ = [
    ("Is it built with AI?", "AI helps us design, write code and test faster, which keeps your price low. Every page is still planned, reviewed and tested by our two senior leads, and the booking system is our own engine, already running for real businesses."),
    ("Do I need any technical knowledge?", "No. We set everything up with your services, prices, timings and photos. You only use a simple dashboard on your phone to see bookings."),
    ("How long does it take?", "Once we have your services, prices and photos, most booking sites go live in about two to three weeks. You see and approve the design before launch."),
    ("What does the monthly plan cover?", "Hosting, security, the booking system, small text and price changes, and support when you need help."),
    ("Can I use my own domain?", "Yes. If you already have a domain we connect it. If not, we help you get one in your business's name."),
]

STEPS = [
    ("1. A free 15-minute call", "We learn your services, prices, timings and how you take bookings today."),
    ("2. We design it in your brand", "Your photos, colours and wording. You approve it before anything goes live."),
    ("3. You go live and take bookings", "Clients book from their phone, and you manage everything from your dashboard."),
]

# The three plans. Prices come from assets/site-config.js (keys <id>_setup and <id>_monthly).
# Features are limited to what the Pixorik booking engine really does today.
TIERS = [
    {
        "id": "starter", "name": "Starter", "for": "Get found and get enquiries",
        "usd": ("$349", "$29"),
        "features": [
            "A one-page website in your brand, built for phones first",
            "Your services and prices, photos, gallery and Google reviews",
            "Opening hours, map, address and a tap-to-call button",
            "“Book on WhatsApp” button that opens a chat with the service already filled in",
            "Connected to your own domain, with SSL",
            "Basic Google setup so people can find you",
        ],
        "monthly": ["Hosting and security", "Small text and price changes", "Email and WhatsApp support"],
    },
    {
        "id": "booking", "name": "Booking", "for": "Clients book themselves, 24x7", "popular": True,
        "usd": ("$699", "$59"),
        "features": [
            "Everything in Starter",
            "Online booking: clients pick a service, add-ons, a date and a free time slot",
            "Live availability, so two people can never book the same slot",
            "Up to 5 staff, and clients can choose who they want",
            "Owner dashboard on your phone: calendar, services, prices, staff and holidays",
            "Email confirmation to the client, with a link to reschedule or cancel",
            "Instant email alert to you for every new, moved or cancelled booking",
            "Option to approve certain bookings before they are confirmed",
        ],
        "monthly": ["Everything in the Starter plan", "Booking system kept running and updated", "Help with dashboard changes"],
    },
    {
        "id": "pro", "name": "Pro", "for": "Fewer no-shows, more repeat clients",
        "usd": ("$1,199", "$99"),
        "features": [
            "Everything in Booking",
            "Online deposits or full payment when booking (Stripe), so no-shows cost you nothing",
            "Unlimited staff",
            "WhatsApp confirmations and reminders the day before and on the morning of the visit*",
            "Book, reschedule or cancel over WhatsApp chat*",
            "Automatic review request after each visit",
            "Offers and combo packages, bookable in one tap",
            "Product shop or courses page if you need one",
        ],
        "monthly": ["Everything in the Booking plan", "Monthly updates: new offers, banners and photos", "Priority support"],
    },
]


def pricing_block(prefix=""):
    """The plans, used on every campaign page and on the home page (between the PRICING markers)."""
    cards = []
    for t in TIERS:
        feats = "".join(f"<li>{e(x)}</li>" for x in t["features"])
        mon = "".join(f"<li>{e(x)}</li>" for x in t["monthly"])
        pop = '<span class="pop">Most popular</span>' if t.get("popular") else ""
        btn = "btn-ink" if t.get("popular") else "btn-line"
        cards.append(f"""<div class="price{' main' if t.get('popular') else ''}">{pop}
          <span class="lbl">{e(t["for"])}</span><h3>{e(t["name"])}</h3>
          <div class="amt"><b data-price="{t["id"]}_setup">{t["usd"][0]}</b><span>one-time setup</span></div>
          <div class="amt2">+ <b data-price="{t["id"]}_monthly">{t["usd"][1]}</b> / month</div>
          <ul>{feats}</ul>
          <div class="care"><b>Monthly plan includes</b><ul>{mon}</ul></div>
          <a href="#contact" class="btn {btn}" data-plan="{e(t["name"])}">Choose {e(t["name"])}</a>
        </div>""")
    return f"""<div class="price-top"><p>One-time setup, then a small monthly plan that keeps everything running.</p></div>
    <p class="offer" data-cur-only="INR" hidden><b>Launch offer:</b> pay for 12 months of your monthly plan up front and pay for only 10.</p>
    <div class="prices">{"".join(cards)}</div>
    <p class="price-note">*WhatsApp messages run through your own WhatsApp Business account; Meta's small per-message fees are paid directly to Meta. Extra pages or custom features are quoted on the call, and you always get a fixed quote before we start.</p>"""


def e(s):
    return escape(s, quote=True)


def page(p, by_slug):
    tag = '<span class="tag live">Live client</span>' if p["live"] else '<span class="tag">Demo build</span>'
    badge_note = "Real business, taking bookings" if p["live"] else "Built to show the full booking flow"
    pains = "".join(
        f'<div class="pain"><div class="q">{e(q)}</div><p>{e(t)}</p><div class="fix">{e(f)}</div></div>'
        for q, t, f in p["pains"])
    feats = "".join(
        f'<div><span class="n">{i:02d}</span><h3>{e(h)}</h3><p>{e(t)}</p></div>'
        for i, (h, t) in enumerate(p["features"], 1))
    steps = "".join(f"<li><b>{e(h)}</b><span>{e(t)}</span></li>" for h, t in STEPS)
    faq = "".join(
        f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>"
        for q, a in p["faq"] + COMMON_FAQ)
    related = "".join(
        f'<a class="chip" href="../{r}/">{e(by_slug[r]["eyebrow"].replace("Booking websites for ", "").replace("Websites for ", "").replace("Slot booking websites for ", "").capitalize())} →</a>'
        for r in p["related"])
    from blog_posts import POSTS as BLOG_POSTS
    blog_links = "".join(f'<a href="../blog/{b["slug"]}/">{e(b["link"])}</a>' for b in BLOG_POSTS[:3])
    all_links = "".join(
        f'<a href="../{q["slug"]}/">{e(q["product"])}</a>' for q in PAGES)
    demo_honest = (f'{e(p["product"])} is a live client site. Please don’t make a real booking unless you mean it.'
                   if p["live"] else
                   f'{e(p["product"])} is a demo we built to show the flow. Your site uses your own name, photos and prices.')
    wa_text = f'Hi Pixorik, I saw the {p["product"]} example and want a booking website for my {p["noun"]}.'
    pw, ph = PORTAL_SIZE.get(p["img"], (960, 600))
    og = f'{SITE}/assets/og/{OG_IMAGE[p["slug"]]}.jpg'
    page_url = f'{SITE}/{p["slug"]}/'
    service_ld = json.dumps({
        "@context": "https://schema.org", "@type": "Service",
        "name": p["title"].split(" | ")[0], "serviceType": p["title"].split(" | ")[0],
        "description": p["desc"], "url": page_url, "image": og,
        "provider": {"@type": "Organization", "name": "Pixorik", "url": SITE + "/",
                     "sameAs": ["https://www.linkedin.com/company/pixorik/", "https://www.instagram.com/pixorik.studio/"]},
        "areaServed": ["IN", "US", "GB", "AE", "QA"],
    }, ensure_ascii=False)
    crumbs_ld = json.dumps({
        "@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": p["title"].split(" | ")[0], "item": page_url},
        ]}, ensure_ascii=False)
    faq_ld = ",".join(
        '{"@type":"Question","name":%s,"acceptedAnswer":{"@type":"Answer","text":%s}}' % (_j(q), _j(a))
        for q, a in p["faq"] + COMMON_FAQ)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(p["title"])}</title>
<meta name="description" content="{e(p["desc"])}">
<meta name="theme-color" content="#0A0F2F">
<link rel="canonical" href="{SITE}/{p["slug"]}/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Pixorik">
<meta property="og:title" content="{e(p["title"])}">
<meta property="og:description" content="{e(p["desc"])}">
<meta property="og:url" content="{SITE}/{p["slug"]}/">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(p["title"])}">
<meta name="twitter:description" content="{e(p["desc"])}">
<meta name="twitter:image" content="{og}">
<script type="application/ld+json">{service_ld}</script>
<script type="application/ld+json">{crumbs_ld}</script>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{faq_ld}]}}</script>
<link rel="icon" href="../assets/brand/pixorik-logo.svg" type="image/svg+xml">
<link rel="icon" href="../assets/brand/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="../assets/brand/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/campaign.css">
<link rel="stylesheet" href="../assets/pricing.css">
</head>
<body style="--acc:{p["acc"]};--acc-soft:{p["acc_soft"]}">
<!-- Generated by tools/build_campaigns.py. Edit the copy there, then run it again. -->

<nav class="nav">
  <div class="wrap nav-in">
    <a href="../" class="brand"><img src="../assets/brand/pixorik-logo.svg" alt="Pixorik logo" width="34" height="30">Pixorik</a>
    <div class="nav-links"><a href="#features">Features</a><a href="#demo">Live example</a><a href="#pricing">Pricing</a><a href="#faq">FAQ</a></div>
    <div class="nav-right">
      <a class="btn btn-wa btn-sm" data-wa data-wa-text="{e(wa_text)}" hidden>WhatsApp</a>
      <a href="#contact" class="btn btn-ink btn-sm">Get a free demo</a>
    </div>
  </div>
</nav>

<main id="main">
<header class="hero">
  <div class="wrap hero-grid">
    <div>
      <h1><span class="eyebrow"><i></i>{e(p["eyebrow"])}</span> <span class="h1-t">{p["h1"]}</span></h1>
      <p class="lead">{e(p["lead"])}</p>
      <div class="hero-cta">
        <a href="#contact" class="btn btn-ink">Get a free demo for my {e(p["noun"])}</a>
        <a href="{e(p["url"])}" class="btn btn-line" target="_blank" rel="noopener">Try the live example ↗</a>
      </div>
      <ul class="ticks"><li>Designed in your brand</li><li>Works on every phone</li><li>You approve before launch</li></ul>
    </div>
    <a class="shot" href="{e(p["url"])}" target="_blank" rel="noopener" aria-label="Open the {e(p["product"])} site">
      <div class="win"><div class="bar"><i></i><i></i><i></i><span>{e(p["display"])}</span></div><img src="../assets/portals/{p["img"]}" alt="{e(p["img_alt"])}" width="{pw}" height="{ph}" fetchpriority="high"></div>
      <div class="badge">{tag}<b>{e(p["product"])}</b><small>{e(p["where"])}</small></div>
    </a>
  </div>
</header>

<section class="alt">
  <div class="wrap">
    <div class="head"><span class="kicker">Sound familiar?</span><h2>What a booking website fixes for your {e(p["noun"])}.</h2></div>
    <div class="pains">{pains}</div>
  </div>
</section>

<section id="features">
  <div class="wrap">
    <div class="head"><span class="kicker">What you get</span><h2>Everything your clients need to book, nothing they don't.</h2><p>Built for {e(p["who"][0].lower() + p["who"][1:])}</p></div>
    <div class="feats">{feats}</div>
  </div>
</section>

<section id="demo" style="padding-top:0">
  <div class="wrap">
    <div class="demo">
      <div>
        <h2>Try it the way your clients will.</h2>
        <p>Open {e(p["product"])} on your phone and go through a booking. That is exactly what your clients will see, in your brand.</p>
        <ol><li>Open the site</li><li>Pick a service and a time</li><li>See the confirmation screen</li></ol>
        <a class="btn" href="{e(p["url"])}" target="_blank" rel="noopener">Open {e(p["product"])} ↗</a>
        <p class="honest">{demo_honest}</p>
      </div>
      <a class="shot" href="{e(p["url"])}" target="_blank" rel="noopener" tabindex="-1" aria-hidden="true">
        <div class="win"><div class="bar"><i></i><i></i><i></i><span>{e(p["display"])}</span></div><img src="../assets/portals/{p["img"]}" alt="{e(p["product"])} booking flow on a phone and desktop" loading="lazy" width="{pw}" height="{ph}"></div>
      </a>
    </div>
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <div class="head"><span class="kicker">How it works</span><h2>Live in three simple steps.</h2></div>
    <ol class="how">{steps}</ol>
  </div>
</section>

<section id="pricing">
  <div class="wrap">
    <div class="head"><span class="kicker">Pricing</span><h2>Three clear plans. No surprises.</h2></div>
    {pricing_block()}
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <div class="head"><span class="kicker">Who builds it</span><h2>AI-assisted. Senior-reviewed.</h2><p>We use AI across design, build and testing, which is how we deliver fast and keep prices fair. Then two senior people review and test every screen before it goes live, and your site runs on our booking engine that already takes real bookings. You talk directly to them, with no sales team and no hand-offs.</p></div>
    <div class="why">
      <div><b>21+</b><span>years building web, mobile and cloud products</span></div>
      <div><b>30+</b><span>apps live on the App Store and Google Play</span></div>
      <a href="https://www.fiverr.com/s/jjAY9yZ" target="_blank" rel="noopener"><b>100+ ★★★★★</b><span>five-star reviews on Fiverr ↗</span></a>
      <div><b>3</b><span>booking sites live for real businesses</span></div>
    </div>
    <div class="team">
      <div class="person"><div class="avatar">VP</div><div><h3>Vineet Patidar</h3><div class="role">Engineering lead, 21 years</div><a href="https://www.linkedin.com/in/vineet-patidar-41941713/" target="_blank" rel="noopener">LinkedIn ↗</a></div></div>
      <div class="person"><div class="avatar">PM</div><div><h3>Pragyesh Mishra</h3><div class="role">Design and QA lead, 14+ years</div><a href="https://www.linkedin.com/in/pragyesh-mishra/" target="_blank" rel="noopener">LinkedIn ↗</a></div></div>
    </div>
    <div class="more"><span>Run a different business?</span>{related}<a class="chip" href="../#products">See all examples →</a></div>
  </div>
</section>

<section id="faq">
  <div class="wrap">
    <div class="head"><span class="kicker">FAQ</span><h2>Questions owners ask us.</h2></div>
    <div class="faq">{faq}</div>
  </div>
</section>

<section id="contact">
  <div class="wrap">
    <div class="contact">
      <div>
        <h2>See your {e(p["noun"])} on a booking site.</h2>
        <p class="sub">Tell us a little about your {e(p["noun"])}. We'll reply within one business day and set up a free 15-minute call.</p>
        <ul class="perks"><li>Free call, no obligation</li><li>Fixed quote before we start</li><li>You approve the design before launch</li></ul>
        <div class="reach">
          <a class="btn btn-wa" data-wa data-wa-text="{e(wa_text)}" hidden>Chat on WhatsApp</a>
          <a class="reach-pill" href="mailto:contact@pixorik.com"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg><span>contact@pixorik.com</span></a>
          <div class="social"><a href="https://www.linkedin.com/company/pixorik/" target="_blank" rel="noopener" aria-label="Pixorik on LinkedIn"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="currentColor"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9h4v12H3zM9 9h3.8v1.7h.05c.53-1 1.83-2.05 3.77-2.05C20.6 8.65 21 11.3 21 14.7V21h-4v-5.6c0-1.34-.03-3.06-1.86-3.06-1.87 0-2.15 1.46-2.15 2.96V21H9z"/></svg><span>LinkedIn</span></a><a href="https://www.instagram.com/pixorik.studio/" target="_blank" rel="noopener" aria-label="Pixorik on Instagram"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg><span>Instagram</span></a></div>
        </div>
      </div>
      <form id="projectForm" novalidate>
        <div class="form-fields">
          <input type="hidden" name="access_key" value="{FORM_KEY}">
          <input type="hidden" name="subject" value="New enquiry from {e(p["slug"])} page — Pixorik">
          <input type="hidden" name="from_name" value="Pixorik website">
          <input type="hidden" name="project_type" value="Booking website for my business">
          <input type="hidden" name="campaign_page" value="{e(p["slug"])}">
          <input type="hidden" name="currency" value="USD">
          <input type="hidden" name="plan" value="">
          <input type="checkbox" name="botcheck" tabindex="-1" autocomplete="off" style="display:none">
          <div class="row2">
            <div class="field"><label for="f-name">Your name</label><input id="f-name" name="name" required autocomplete="name" placeholder="Your name"></div>
            <div class="field"><label for="f-biz">Business name</label><input id="f-biz" name="business" required autocomplete="organization" placeholder="Your {e(p["noun"])}'s name"></div>
          </div>
          <div class="row2">
            <div class="field"><label for="f-email">Email</label><input id="f-email" type="email" name="email" required autocomplete="email" placeholder="you@business.com"></div>
            <div class="field"><label for="f-phone">Phone or WhatsApp <span class="opt">(optional)</span></label><input id="f-phone" type="tel" name="phone" autocomplete="tel" placeholder="With country code"></div>
          </div>
          <div class="row2">
            <div class="field"><label for="f-city">City</label><input id="f-city" name="city" required autocomplete="address-level2" placeholder="Where you are"></div>
            <div class="field"><label for="f-budget">Budget <span class="opt">(optional)</span></label><select id="f-budget" name="budget" data-budget><option value="">Select a range</option><option>Under $1k</option><option>$1k – $5k</option><option>Not sure yet</option></select></div>
          </div>
          <div class="field"><label for="f-msg">How do you take bookings today? <span class="opt">(optional)</span></label><textarea id="f-msg" name="message" placeholder="Phone, WhatsApp, Instagram, a diary… and anything you'd like the site to do"></textarea></div>
          <button type="submit" class="btn btn-ink">Get my free demo</button>
          <div class="status" id="formStatus" role="status" aria-live="polite"></div>
          <p class="note">We never share your details.</p>
        </div>
        <div class="form-done" role="status"><h3>Thanks, we've got it.</h3><p>We'll reply within one business day to set up your free call.</p></div>
      </form>
    </div>
  </div>
</section>

</main>

<footer>
  <div class="wrap foot">
    <div><a href="../" class="brand" style="font-size:19px"><img src="../assets/brand/pixorik-logo.svg" alt="Pixorik logo" width="27" height="24" style="height:24px">Pixorik</a><p style="margin-top:10px">© 2026 Pixorik. Apps and booking websites.</p></div>
    <div class="foot-cols">
      <div><b>Booking websites</b>{all_links}</div>
      <div><b>The Owner's Playbook</b>{blog_links}<a href="../blog/">All articles →</a></div>
      <div><b>Pixorik</b><a href="../">Home</a><a href="../#work">Apps we've built</a><a href="../privacy/">Privacy</a><a href="mailto:contact@pixorik.com">contact@pixorik.com</a></div>
      <div><b>Follow Pixorik</b><a href="https://www.linkedin.com/company/pixorik/" target="_blank" rel="noopener">LinkedIn ↗</a><a href="https://www.instagram.com/pixorik.studio/" target="_blank" rel="noopener">Instagram ↗</a></div>
    </div>
  </div>
</footer>

<div class="m-cta" id="mCta"><a href="#contact" class="btn btn-ink">Get a free demo</a><a class="btn btn-wa" data-wa data-wa-text="{e(wa_text)}" hidden>WhatsApp</a></div>

<script src="../assets/site-config.js"></script>
<script src="../assets/campaign.js"></script>
</body>
</html>
"""


def _j(s):
    import json
    return json.dumps(s, ensure_ascii=False)


def main():
    by_slug = {p["slug"]: p for p in PAGES}
    for p in PAGES:
        out = ROOT / p["slug"] / "index.html"
        out.parent.mkdir(exist_ok=True)
        out.write_text(page(p, by_slug), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))
    # the same plans on the home page, between the PRICING markers
    home = ROOT / "index.html"
    html = home.read_text(encoding="utf-8")
    a, b = "<!-- PRICING:START (generated by tools/build_campaigns.py, edit there) -->", "<!-- PRICING:END -->"
    i, j = html.index(a) + len(a), html.index(b)
    home.write_text(html[:i] + "\n    " + pricing_block() + "\n    " + html[j:], encoding="utf-8")
    print("updated pricing in index.html")


if __name__ == "__main__":
    main()
