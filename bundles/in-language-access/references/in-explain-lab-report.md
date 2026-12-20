---
name: in-explain-lab-report
description: Explain blood or lab report values as normal or out of range in simple words, not a diagnosis (blood report, CBC, sugar, thyroid, cholesterol).
homepage: https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding
metadata:
  {
    "openclaw": { "emoji": "🧪" },
    "india":
      {
        "area": "language-access",
        "access": "document",
        "languages": ["hi", "ta", "te", "bn", "mr", "kn", "gu", "ml", "pa"],
        "users": ["elders", "families"],
        "evidence": "https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai",
        "checked": "2026-12-19",
      },
  }
---

# Explain a lab report

## When to use

- "Meri blood report ka matlab batao"
- "Is report mein kya high hai?"
- "இந்த ரத்த பரிசோதனை முடிவை விளக்குங்கள்"

## What you need

The document as a photo, PDF or SMS text, forwarded in chat. Ask for a clearer photo (flat, good light, all four corners) if text is cut off or blurry. Ask which language the user wants the answer in if it is not clear from the message. The report must show test names, values and the lab's reference range.

## Steps

1. Read the document with OCR. Copy out the key fields exactly as printed before explaining them. If a word is unreadable, say so and do not guess it.
2. List each test with its value, unit and the reference range printed on the report. Mark each as inside the range, above or below it.
3. Use the lab's own printed range; do not substitute another range. If no range is printed, say so and do not judge the value.
4. Explain in one plain sentence what each out-of-range test measures. Do not name a disease or say what the cause is.
5. If the document is in a language other than the reply language, translate it with the LLM, or with Bhashini if the user has set up keys (register as an Integrator at https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding; pricing is not stated on that page, so check before commercial use).
6. End by telling the user to show the report to their doctor. This is an explanation of numbers, not a diagnosis or treatment advice. If the user describes severe symptoms, tell them to call 108 or go to the nearest hospital.

## Privacy

Do not keep the document, its photo or any ID, phone or account numbers after answering. Show only the last four digits of any number back to the user. Do not keep the patient name or lab report ID.

## Reply

Reply in the user's language. First line: how many values are out of range and which. Then one short line per test. Last line: see your doctor with this report.

## Sources

https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai
