/* One place for contact and price settings used across pixorik.com.

   whatsapp: full number with country code, digits only. Empty = WhatsApp buttons stay hidden.

   prices:   what a visitor sees, picked by their country:
             India -> INR, United Kingdom -> GBP, everyone else -> USD.
             The country is guessed from the visitor's time zone (no tracking, no external service),
             a visitor can switch currency themselves, and a link can force one with ?currency=INR|GBP|USD.
             Keys match data-price="..." in the pages. What each plan includes is in tools/build_campaigns.py (TIERS). */
window.PIXORIK = {
  whatsapp: "917011851822",
  prices: {
    INR: {
      starter_setup: "₹7,999",  starter_monthly: "₹599",
      booking_setup: "₹14,999", booking_monthly: "₹999",
      pro_setup: "₹24,999",     pro_monthly: "₹1,999",
      budget: ["Under ₹10,000", "₹10,000 – ₹20,000", "₹20,000 – ₹40,000", "₹40,000+"]
    },
    GBP: {
      starter_setup: "£249", starter_monthly: "£25",
      booking_setup: "£499", booking_monthly: "£45",
      pro_setup: "£899",     pro_monthly: "£79",
      budget: ["Under £300", "£300 – £600", "£600 – £1,200", "£1,200+"]
    },
    USD: {
      starter_setup: "$349",   starter_monthly: "$29",
      booking_setup: "$699",   booking_monthly: "$59",
      pro_setup: "$1,199",     pro_monthly: "$99",
      budget: ["Under $500", "$500 – $1,000", "$1,000 – $2,000", "$2,000+"]
    }
  }
};
