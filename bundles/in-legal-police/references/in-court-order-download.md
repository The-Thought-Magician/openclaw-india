---
name: in-court-order-download
description: Fetch an order or judgment copy from eCourts case history and explain it in plain words (court order, judgment, CNR, order copy)
homepage: https://services.ecourts.gov.in/ecourtindia_v6/
metadata:
  {
    "openclaw": { "emoji": "📄", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "legal-police",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["litigants", "students"],
        "evidence": "https://www.drishtiias.com/daily-updates/daily-news-analysis/digital-transformation-of-indian-judiciary/print_manually",
        "checked": "2026-12-19",
      },
  }
---

# Download court order/judgment

## When to use

- "Order ki copy chahiye CNR ..."
- "Judgment ka matlab simple bhasha mein batao"
- "Download the last order of my case"

## What you need

The CNR or case number, and which order or date the user wants. The user must be present for the captcha. If the user already has the PDF, read that instead.

## Steps

1. Open the browser on the user's machine at https://services.ecourts.gov.in/ecourtindia_v6/ and find the case by CNR or case number (see `in-case-status-cnr`).
2. If a captcha shows, ask the user to type it, or to send it in chat for this one use; never try to bypass it.
3. In the case history, open the orders or judgments section, choose the order by date and download the PDF. Some courts publish orders only on the High Court site; if so, use that court's official site.
4. Read the order and summarise: who the parties are, what was decided or what was directed, any dates to appear or comply by, and any deadline for appeal. Say the dates as printed; do not calculate limitation periods.
5. Explain legal words in simple language and offer a translation (`in-document-translate-legal`).
6. This is an explanation, not legal advice; tell the user to show the order to a lawyer before acting.
7. If the portal is down or slow, say so, give the link and ask the user to try later. If the page layout has changed, describe what you see and ask the user to confirm before you go on.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the order text or party details after the answer. Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

Reply in the user's language, short, with the key fact first, then the next action. Say plainly that this is an explanation of the official process, not legal advice, and point to a lawyer or the District Legal Services Authority for decisions.

## Sources

https://services.ecourts.gov.in/ecourtindia_v6/
