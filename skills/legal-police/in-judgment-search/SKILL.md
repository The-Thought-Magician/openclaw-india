---
name: in-judgment-search
description: Find Supreme Court or High Court judgments on a topic using the eCourts judgments portal (judgment search, case law, cheque bounce, SC judgment)
homepage: https://judgments.ecourts.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "🔎",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "legal-police",
      "access": "browser_login",
      "languages": [
        "en",
        "hi"
      ],
      "users": [
        "journalists",
        "lawyers",
        "students"
      ],
      "evidence": "https://www.drishtiias.com/daily-updates/daily-news-analysis/digital-transformation-of-indian-judiciary/print_manually",
      "checked": "2026-12-19"
    }
  }
---

# Find judgments by topic

## When to use

- "Cheque bounce par Supreme Court ka judgment"
- "Find High Court judgments on tenant eviction"
- "Section 138 par latest judgment dikhao"

## What you need

The topic or keywords, the court (Supreme Court or a High Court), and a rough year range if the user has one.
The user must type the captcha.

## Steps

1. Ask for keywords, court and year range. Keep the keywords to the legal point, not the client's names.
2. Open https://judgments.ecourts.gov.in/ in the OpenClaw browser on the user's machine. It has a captcha and no open API.
3. Choose the court, enter the keywords and dates, and ask the user to type the captcha.
4. Read the first results: case name, court, date, bench. Open one or two most relevant and summarise the holding in plain words.
5. Indian Kanoon (https://indiankanoon.org/) is another source; its API is paid and needs an account, so only use its public pages in the user's browser and only if the user asks.
6. If the portal is down, the captcha keeps failing or the page has changed, say so and give the link for the user to try later.
7. State that a summary is not a substitute for reading the judgment, and that a lawyer should confirm whether it still applies.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the user's case details after the chat.

## Reply

Reply in the user's language. Give two or three judgments, each as: court, date, one-line holding, link. End with the next search idea.

## Sources

https://judgments.ecourts.gov.in/
https://indiankanoon.org/
