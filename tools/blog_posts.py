"""Articles for the Pixorik blog ("The Owner's Playbook").

Add a new article by copying one dict below, then run:   python3 tools/build_blog.py

Body format (kept deliberately small):
  ## Heading          -> section heading (shown in the table of contents)
  ### Heading         -> smaller heading
  - item             -> bullet list (consecutive lines)
  1. item            -> numbered list
  > text             -> highlighted callout
  **bold**, [text](url) inside any line
  a blank line separates paragraphs
Newest article first. "date" is ISO (YYYY-MM-DD). "cta" is the campaign page the article sells.
"""

POSTS = [
    {
        "slug": "website-speed-score-bookings",
        "meta": "Our own site scores 99 on Google PageSpeed for mobile. Why speed and SEO decide whether a salon or clinic gets the booking, and how to test yours in a minute.",
        "title": "Our website scores 99 on Google. Here's why that matters for your bookings",
        "link": "Our site scores 99 on Google. Does yours?",
        "seo_title": "Website speed and SEO for salons and clinics: why it matters",
        "desc": "pixorik.com scores 99 for performance and 100 for SEO on Google PageSpeed Insights. Here is what those scores mean, why a slow site quietly loses bookings, and how to test your own website in one minute.",
        "kicker": "Speed and SEO",
        "date": "2026-12-18",
        "read": 5,
        "img": "assets/blog/pixorik-pagespeed.webp",
        "og": "assets/og/pagespeed.jpg",
        "cta": "salon-booking-website",
        "body": """
We ran our own website through Google's free speed test, PageSpeed Insights, on 18 December 2026. On mobile it scored **99 for performance and a perfect 100 for accessibility, best practices and SEO.** On desktop: 99, 96, 100 and 100.

We are sharing it for one simple reason. If we build your booking website, this is the standard it gets built to.

## What these four scores mean

Google's test checks your page the way a phone on an average connection would see it, and gives four scores out of 100:

- **Performance:** how fast the page appears and becomes usable. Above 90 is green, which Google calls good.
- **Accessibility:** whether everyone can use it, including people with weak eyesight or who use a screen reader. Clear text, good contrast, labelled buttons.
- **Best practices:** security and modern, error-free code.
- **SEO:** whether Google can read and understand the page: titles, descriptions, links and mobile-friendliness.

## Why speed decides who gets the booking

Your client is standing at a bus stop with one bar of signal, comparing three salons. The one that opens first gets the first look, and often the booking.

Google's own research on mobile pages found that **53% of visits are abandoned if a page takes longer than 3 seconds to load**, and that the chance of someone leaving rises sharply with every extra second.

> A beautiful website that loads slowly is a beautiful website nobody sees.

## Does speed help you rank on Google?

Yes, but honestly, it is not the only thing. Google says it uses page experience signals like speed, called Core Web Vitals, in its ranking systems. It also says great, relevant content matters more.

Think of it like a shop. Good products bring people in. A clean, quick, easy shop makes them stay and buy. A fast, well-built site gives your good reviews, photos and prices the best chance to show up and convert.

## Why most small business sites score badly

Most local business websites we test land in the orange or red. The usual reasons are:

- **Heavy page builders and plugins** that load code the page never uses.
- **Huge photos**, straight from the camera, sometimes 5 MB each.
- **Cheap shared hosting** that is far from your visitors.
- **Pop-ups, sliders and chat widgets** all loading before your content.
- **Missing basics** like page titles, descriptions and text for images, so Google can't tell what the page is about.

## How we build for 99

- **Phone first.** Every page is designed for a phone, then scaled up.
- **Light, modern images** (WebP), sized to the screen they are shown on.
- **No bloat.** No heavy theme or page builder, only the code the page needs.
- **Fast global hosting**, so the site opens quickly in Lucknow, London or Austin.
- **SEO built in:** page titles, descriptions, Google-friendly structured data and a sitemap, from day one.

## Test your own website in one minute

1. Open [PageSpeed Insights](https://pagespeed.web.dev/) on your laptop or phone.
2. Paste your website address and press **Analyze**.
3. Look at the four circles. Check the **Mobile** tab first, because most of your clients book from a phone.

Green (90 to 100) is good. Orange (50 to 89) needs work. Red (below 50) is costing you clients right now.

Not sure what your score means? Send us your website link on WhatsApp and we will tell you your score and the three fixes that would help most, free.
""",
    },
    {
        "slug": "salon-bookings-at-midnight",
        "meta": "Most salon enquiries arrive when you're closed or busy. Why online booking fills more chairs than calls and Instagram DMs, and how to set it up.",  # <=155 chars, for search results; "desc" is the longer on-page lead
        "title": "Your salon gets booking requests at midnight. Who's answering?",
        "link": "Your salon's best clients book at midnight",
        "seo_title": "Salon online booking: stop losing clients after hours",
        "desc": "Most salon enquiries arrive when you are closed or busy with a client. Here is why an online booking system fills more chairs than a phone and Instagram DMs, and how to set one up.",
        "kicker": "Bookings",
        "date": "2026-12-18",
        "read": 6,
        "img": "bloom.webp",
        "cta": "salon-booking-website",
        "body": """
It is 11:40 at night. A bride-to-be is scrolling Instagram, sees your work, and sends a DM: "Hi, kya Saturday 4 baje slot milega? Price kitna hai?"

You are asleep. By the time you reply at 10 the next morning, she has already booked with the salon whose website let her pick a time in thirty seconds.

That is the quiet leak in most salons. Not bad service, not high prices. Just **the gap between when clients want to book and when you can answer.**

## When clients actually try to book

Look at your own WhatsApp and Instagram. Most owners who check are surprised by how many enquiries come in after closing time, on Sunday, or while their hands are full with a facial or a colour.

Clients decide in the moment. If booking takes a phone call during working hours, many of them simply move on to the next salon in their feed.

> A client who has to wait for a reply is a client who keeps scrolling.

## Why DMs and phone calls leak bookings

Taking bookings over the phone, WhatsApp and Instagram feels free, but it has hidden costs:

- **You answer late.** Every hour between question and reply loses some clients.
- **The same questions, again and again.** "Price?", "Open on Sunday?", "Kal slot hai?" Each one takes you away from a paying client.
- **Double bookings and forgotten slots.** A booking written in a diary, a chat and your memory is easy to lose.
- **Weekdays stay empty.** Saturdays overflow, but nobody knows Tuesday at 3 pm is free.

## What an online booking system changes

With a booking website, your client sees your services, prices and free slots, picks one and gets a confirmation. You get the booking on your phone. Nobody waits for anybody.

- **Clients book 24x7**, including the midnight scrollers.
- **Live availability** means two people can never get the same slot.
- **Confirmations go out automatically**, so fewer clients forget.
- **Your quiet hours are visible**, so they fill up instead of staying empty.
- **Your prices and combos sell themselves** right next to the Book button.

## "But my clients like to call"

Some will, and that is fine. A booking site does not remove your phone number. It simply gives everyone else a faster way in. Older clients keep calling, and the 24-year-old who hates phone calls books online at midnight.

## How to set it up without stress

1. **Write down your services, prices and durations.** A rough list on paper is enough to start.
2. **Decide your working hours and breaks**, and which staff do which services.
3. **Collect 10 to 15 good photos** of your work and your salon.
4. **Put the booking link everywhere:** Instagram bio, WhatsApp Business profile, Google Business Profile and your visiting card.

That last step matters most. The link in your Instagram bio turns every reel into a booking button.

## A real example

[Bloom Makeovers](https://bloom-makeovers.web.app/), a ladies' salon in Lucknow, now takes bookings online. Clients pick a service, a date and a free slot in under a minute, and the owner sees every booking on her phone. Open it on your phone and try the flow yourself: that is exactly what your clients would see, in your brand.
""",
    },
    {
        "slug": "fresha-new-client-fee-explained",
        "meta": "Fresha and Booksy charge per team member and take a commission on new clients. How those fees add up, and when your own booking site costs less.",  # <=155 chars, for search results; "desc" is the longer on-page lead
        "title": "Fresha's 20% new client fee, explained (and when your own booking site wins)",
        "link": "The 20% fee hiding in your booking app",
        "seo_title": "Fresha new client fee explained, plus an alternative",
        "desc": "Fresha, Booksy and similar apps charge per team member and take a commission on new marketplace clients. Here is how those fees add up, and when your own booking website costs less.",
        "kicker": "Costs",
        "date": "2026-12-18",
        "read": 7,
        "img": "coal.webp",
        "cta": "hair-salon-deposit-booking",
        "body": """
Booking apps like Fresha and Booksy are good products. They are also businesses, and their pricing is built so that **the more you grow, the more you pay.** Before you lock in, it helps to know exactly where the money goes.

All prices below are from the companies' own US pricing pages in December 2026. They change often and differ by country, so check the current page before you decide.

## How Fresha charges

- **Subscription per team member:** Fresha lists $19.95 a month for one bookable person, or $14.95 a month per bookable team member on its Team plan.
- **Payment processing:** 2.79% + $0.20 on online payments, 2.29% + $0.20 in person.
- **New client fee:** 20% of the first appointment, with a minimum of $6, when a new client finds you through the Fresha marketplace.

To be fair to Fresha, that 20% fee only applies to brand-new clients who come from its marketplace. Returning clients, and bookings from your own link, Instagram or Facebook, are free of it.

## How Booksy charges

- **Subscription:** $34.99 a month, plus $20 a month for each additional team member.
- **Boost (optional marketplace promotion):** 30% of the first visit for a client who books through Boost.

## What that looks like for a 4-person salon

Here is a simple example, before payment processing and taxes:

- **Fresha Team plan:** 4 x $14.95 = about $60 a month, plus 20% of every new marketplace client's first visit. Ten new marketplace clients at $80 each adds $160 in one month.
- **Booksy:** $34.99 + 3 x $20 = about $95 a month, plus 30% on any Boost clients.
- **Your own booking site (Pixorik Booking plan):** a one-time setup and $59 a month for up to 5 staff in the US. No commission on any client, ever.

Hire a fifth stylist and the app bill goes up again. Your own site stays the same.

> The real question is not "which app is cheapest?" It is "who owns the client relationship?"

## What the apps do better

Honesty matters here, so:

- **Discovery.** A marketplace can send you clients who have never heard of you. Your own website will not do that on day one.
- **Point of sale and stock.** Big platforms bundle tills, inventory and payroll features.
- **Zero setup.** You can sign up tonight.

If you are brand new, with no Instagram following and no repeat clients, a marketplace can help you start.

## When your own booking website wins

Your own site makes more sense when:

- **Most clients already find you** through Instagram, Google, word of mouth or walking past.
- **You have, or plan to hire, several staff**, so per-person pricing keeps climbing.
- **You want your brand**, not a listing next to the salon down the road.
- **You want the client list**, so you can send offers and reminders without paying per contact.

Many salons do both: stay listed on a marketplace for discovery, and send everyone else, including all repeat clients, to their own booking link.

## The bottom line

Do the maths with your own numbers: team size, new clients per month and average bill. If most of your clients already know you, paying a commission to meet them again does not make sense. A booking website in your own name, with a fixed monthly fee, usually wins within the first year.

Sources: [Fresha pricing](https://www.fresha.com/pricing), [Fresha new client fee](https://www.fresha.com/help-center/knowledge-base/billing-and-fees/101357-about-the-marketplace-new-client-fee), [Booksy pricing](https://biz.booksy.com/en-us/pricing-plans).
""",
    },
    {
        "slug": "stop-salon-no-shows",
        "meta": "No-shows cost salons and clinics real money every month. Seven practical fixes, from reminders to deposits, that cut no-shows without upsetting clients.",  # <=155 chars, for search results; "desc" is the longer on-page lead
        "title": "No-shows are eating your Saturdays. 7 fixes that actually work",
        "link": "7 ways to stop no-shows for good",
        "seo_title": "How to reduce salon and clinic no-shows: 7 fixes",
        "desc": "No-shows and late cancellations cost salons and clinics a real share of their monthly income. Seven practical fixes, from reminders to deposits, that cut no-shows without upsetting good clients.",
        "kicker": "No-shows",
        "date": "2026-12-18",
        "read": 6,
        "img": "molara.webp",
        "cta": "hair-salon-deposit-booking",
        "body": """
A client books a two-hour colour for Saturday afternoon. You turn down two other people for that slot. She doesn't come, and she doesn't answer the phone.

That hour is gone for good. You cannot sell it again.

## How big is the problem?

In a December 2025 survey of more than 200 UK beauty and wellness businesses by Fresha:

- **Hair and beauty businesses lost about 7% of monthly revenue** to cancellations and no-shows on average.
- **62% of clients** said they give less than 24 hours' notice when they cancel.
- **55% of owners** said no-shows make them work longer hours.

On a salon taking ₹3 lakh or £15,000 a month, 7% is a serious number. Here is how to win most of it back.

## 1. Make booking clear and in writing

A booking said over the phone is easy to forget, for both of you. When clients book online they see the date, time and service on screen, and they get a written confirmation. That alone removes a lot of "I thought it was Sunday."

## 2. Send reminders, twice

Send one reminder the day before and one on the morning of the visit. WhatsApp works best in India, and email or text works well in the UK and US. Most no-shows are not rude, they simply forgot.

## 3. Make cancelling easy

It sounds backwards, but it works. If cancelling means an awkward phone call, people just don't turn up. Put a reschedule and cancel link in every confirmation, and you get the slot back in time to fill it.

## 4. Take a small deposit for long or high-value services

For bridal makeup, colour, extensions or a long treatment, ask for a deposit at booking that comes off the final bill. Clients who have paid something turn up. Good clients don't mind, because it protects their slot too.

## 5. Write a simple cancellation policy

Two lines are enough: how much notice you need, and what happens to the deposit if they cancel late. Show it at booking, not after something goes wrong.

## 6. Keep a waiting list for busy days

When someone cancels a Saturday slot, message the people who wanted Saturday. An online booking system makes the freed slot visible instantly, so it often gets rebooked within the hour.

## 7. Notice the repeat offenders

Most no-shows come from a small group of clients. Ask those clients for a deposit next time, or for confirmation the day before. Your loyal clients never need to feel the policy.

> Reminders stop clients who forget. Deposits stop clients who don't care. You need both.

## Where to start

Start with steps 1 to 3 this week: written confirmations, two reminders and an easy reschedule link. Add deposits only for your longest services. A booking website can do all of this automatically, so you are not chasing anyone on WhatsApp.

Source: [Fresha UK cancellations study](https://www.fresha.com/en-GB/blog/cancellations-cost-study).
""",
    },
    {
        "slug": "salon-booking-website-cost",
        "meta": "What a salon or clinic booking website really costs in India, the UK and the US: setup, monthly fees, hidden costs and what to ask before you pay.",  # <=155 chars, for search results; "desc" is the longer on-page lead
        "title": "What a salon booking website really costs in 2027 (India, UK and US)",
        "link": "What a booking website really costs",
        "seo_title": "Salon booking website cost in India, UK and US (2027)",
        "desc": "An honest breakdown of what a booking website for a salon, clinic or local business costs in India, the UK and the US: setup, monthly fees, hidden costs and what to ask before you pay.",
        "kicker": "Pricing",
        "date": "2026-12-18",
        "read": 6,
        "img": "dsh.webp",
        "cta": "salon-booking-website",
        "body": """
Ask five agencies what a booking website costs and you will hear five answers, from "₹5,000" to "₹2 lakh". Both can be honest. The difference is what you actually get.

Here is a plain guide, so you can compare quotes properly.

## The three kinds of "website"

1. **A brochure site.** Your services, photos, address and a WhatsApp button. Clients still have to message you to book.
2. **A booking website.** Clients pick a service, a date and a free time slot online. You see bookings in a dashboard and everyone gets a confirmation.
3. **Booking plus payments and automation.** Deposits, WhatsApp reminders, review requests, offers and maybe a shop.

Most salons and clinics need the second, and grow into the third.

## Typical prices in December 2026

These are typical market ranges, not fixed rules.

### India

- **Brochure site:** ₹5,000 to ₹15,000 one-time, often on a template.
- **Booking website:** ₹15,000 to ₹50,000 setup, plus ₹500 to ₹2,000 a month for hosting and support.
- **Custom app-style system:** ₹1 lakh and up.

### UK

- **Brochure site:** £200 to £800.
- **Booking website:** £500 to £2,000 setup, plus £25 to £80 a month.

### US

- **Brochure site:** $300 to $1,000.
- **Booking website:** $700 to $2,500 setup, plus $30 to $100 a month.

For comparison, booking apps usually charge per staff member every month, and some take a commission on new clients. We broke that down in [The 20% fee hiding in your booking app](../fresha-new-client-fee-explained/).

## The hidden costs to ask about

- **Who pays for hosting and the domain** after year one?
- **Is the booking system yours, or a third-party plugin** with its own monthly fee?
- **Are there per-booking or per-staff charges?**
- **Who makes changes** when your prices change, and is that included?
- **Do WhatsApp reminders cost extra?** Meta charges small per-message fees for business messages.
- **Does it work well on phones?** Most of your clients will book from one.

> A cheap site that nobody can book on is the most expensive kind.

## What Pixorik charges

We publish our prices, because we think you should not have to ask. In India our plans start at ₹7,999 setup with ₹599 a month, and the full booking plan is ₹14,999 setup with ₹999 a month. The UK and US prices are on the same page, shown in your currency. No commission on bookings, and no per-staff fee up to five staff.

## How to choose

- **Ask for a live example** you can book on from your phone.
- **Ask for a fixed quote in writing** before any work starts.
- **Make sure you approve the design** before it goes live.
- **Check who you will talk to** when something needs changing.

If an agency cannot show you a real, working booking site, keep looking.
""",
    },
]
