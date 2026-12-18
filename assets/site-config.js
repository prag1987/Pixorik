/* One place for contact and price settings used across pixorik.com.

   whatsapp: full number with country code, digits only. Empty = WhatsApp buttons stay hidden.

   prices:   what a visitor sees, picked by their country:
             India -> INR, United Kingdom -> GBP, UAE -> AED, Qatar -> QAR, everyone else -> USD.
             The country is guessed from the visitor's time zone (no tracking, no external service),
             There is no visible switch. A link can force one with ?currency=INR|GBP|AED|QAR|USD (for DMs).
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
    AED: {
      starter_setup: "AED 1,499", starter_monthly: "AED 149",
      booking_setup: "AED 2,999", booking_monthly: "AED 249",
      pro_setup: "AED 4,999",     pro_monthly: "AED 449",
      budget: ["Under AED 2,000", "AED 2,000 – 4,000", "AED 4,000 – 8,000", "AED 8,000+"]
    },
    QAR: {
      starter_setup: "QAR 1,499", starter_monthly: "QAR 149",
      booking_setup: "QAR 2,999", booking_monthly: "QAR 249",
      pro_setup: "QAR 4,999",     pro_monthly: "QAR 449",
      budget: ["Under QAR 2,000", "QAR 2,000 – 4,000", "QAR 4,000 – 8,000", "QAR 8,000+"]
    },
    USD: {
      starter_setup: "$349",   starter_monthly: "$29",
      booking_setup: "$699",   booking_monthly: "$59",
      pro_setup: "$1,199",     pro_monthly: "$99",
      budget: ["Under $500", "$500 – $1,000", "$1,000 – $2,000", "$2,000+"]
    }
  }
};
