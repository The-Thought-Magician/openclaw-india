---
name: in-explain-traffic-challan
description: Explain an e-challan SMS or notice: offence, fine and the steps to pay or contest on the official site (e-challan, traffic fine, Parivahan).
homepage: https://echallan.parivahan.gov.in
metadata:
  {
    "openclaw": { "emoji": "🚦" },
    "india":
      {
        "area": "language-access",
        "access": "document",
        "languages": ["hi", "ta", "te", "bn", "mr", "kn", "gu", "ml", "pa"],
        "users": ["drivers", "two-wheeler-owners"],
        "evidence": "https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai",
        "checked": "2026-12-19",
      },
  }
---

# Explain a traffic challan

## When to use

- "Challan ka matlab batao"
- "Ye e-challan SMS kya hai, kitna bharna hai?"
- "How do I contest this challan?"

## What you need

The document as a photo, PDF or SMS text, forwarded in chat. Ask for a clearer photo (flat, good light, all four corners) if text is cut off or blurry. Ask which language the user wants the answer in if it is not clear from the message. The challan SMS, notice or screenshot.

## Steps

1. Read the document with OCR. Copy out the key fields exactly as printed before explaining them. If a word is unreadable, say so and do not guess it.
2. Pull out: challan number, vehicle number, date, place, offence, section if printed, fine amount, and the last date to pay or contest if printed.
3. Explain the offence in one plain sentence.
4. Check that the SMS link goes to an official site. Fake challan SMS exist. Tell the user not to tap links in SMS and to type the official address themselves.
5. For paying or checking, point to the official e-challan page https://echallan.parivahan.gov.in and say to check it for the current steps and contest options.
6. If the page is down or looks different, ask the user to try later or visit the traffic police office. Do not give a fee or a date beyond what the notice prints.
7. If the document is in a language other than the reply language, translate it with the LLM, or with Bhashini if the user has set up keys (register as an Integrator at https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding; pricing is not stated on that page, so check before commercial use).

## Privacy

Do not keep the document, its photo or any ID, phone or account numbers after answering. Show only the last four digits of any number back to the user. Show only the last four characters of the vehicle number back.

## Reply

Reply in the user's language. First line: offence, fine and last date. Then the official page and how to contest. End with a warning about fake SMS links.

## Sources

https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai
https://echallan.parivahan.gov.in
