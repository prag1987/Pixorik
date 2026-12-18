PIXORIK WEBSITE (v2, refreshed design) — READY TO HOST
================================
Everything is wired up. All app logos and screenshots are connected.

FOLDER STRUCTURE
  pixorik/
    index.html                 <- the website (open this)
    README.txt                 <- this file
    assets/
      brand/pixorik-logo.svg   <- your Pixorik logo (used in nav + footer)
      ux/ux-1.png, ux-2.png    <- UI/UX design banners
      icons/                   <- app logos (auto-shown on cards)
      shots/                   <- app screenshots (auto-shown in popups)

WHAT'S ALREADY DONE
  - Every app card shows its real logo (except Saginaw - no logo was
    provided, shows a gradient initial instead; fine as fallback).
  - Every app popup shows its real screenshots.
  - Nav and footer show the Pixorik logo.
  - v2: new light look built on the logo colours (navy + sky blue).
  - Hero screen strip: edit the STRIP list in index.html to change
    which screenshots scroll across the top.
  - App list: edit the APPS list in index.html to add/remove apps.
  - Screenshots containing personal data (names/phones/addresses) were
    removed for privacy: 1 towing screen, 1 CLIP screen, 1 Tipsy screen.

3 THINGS TO DO BEFORE GOING LIVE
  1) FORM: go to web3forms.com, get a free key, and in index.html
     replace  YOUR_WEB3FORMS_KEY_HERE  with it. Then form emails reach you.
  2) EMAIL: replace contact@pixorik.com with your real email (footer + form).
  3) TEAM PHOTOS (optional): drop headshots in assets/ and swap the
     VP / PM initials in the two team cards for <img> tags.
  4) NDA CHECK: confirm with Vineet which government/healthcare apps
     (mosquito, UC Davis) may be shown publicly. To remove one, delete
     its block from the APPS list in index.html.

HOW TO HOST (easiest)
  - Go to netlify.com (free). Drag the whole "pixorik" folder onto it.
  - It goes live with a free URL. Later connect your pixorik.com domain.

CAMPAIGN PAGES, PRICING AND WHATSAPP (Dec 2026)
  - One landing page per product, for ads, Instagram DMs and outreach:
      /salon-booking-website/        Bloom Makeovers (live)
      /hair-salon-deposit-booking/   Coal and Curls (demo)
      /dental-clinic-website/        Molara Dental Care (demo)
      /skin-clinic-website/          Dermelle Skin Clinic (demo)
      /restaurant-website/           The Concept Headquarters (live)
      /turf-booking-website/         Dynamic Sports Hub (live)
    They are generated: edit the copy in tools/build_campaigns.py, then run
      python3 tools/build_campaigns.py
    That rewrites the six pages and the pricing block on the home page.
  - Prices and the WhatsApp number live in assets/site-config.js.
    Visitors in India see INR, in the UK GBP, in the UAE AED, in Qatar QAR, everyone else USD (guessed from the
    time zone, no tracking). There is no visible currency switch; a link can force one:
      https://pixorik.com/salon-booking-website/?currency=GBP
  - What each plan (Starter, Booking, Pro) includes: TIERS in tools/build_campaigns.py.
  - Every enquiry email says which page, plan and currency it came from.

BLOG ("THE OWNER'S PLAYBOOK", Dec 2026)
  - Lives at /blog/. Articles are in tools/blog_posts.py (simple text format, explained at the top).
  - To add an article: copy one entry, put it FIRST in the list, then run
      python3 tools/build_blog.py
      python3 tools/build_campaigns.py   (so the footer of the campaign pages shows the newest titles)
  - build_blog.py also writes sitemap.xml, robots.txt and blog/feed.xml, and puts the three newest
    article links in the home page footer.
  - After the first deploy, submit https://pixorik.com/sitemap.xml in Google Search Console.
