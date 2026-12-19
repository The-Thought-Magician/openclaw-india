---
name: in-bhashini-for-govt-sites
description: Translate a government portal page or PDF into the user's language using Bhashini (Hindi, Tamil, Telugu, Bengali, translate website, anuvad)
homepage: https://bhashini.gov.in
metadata:
  {
    "openclaw": { "emoji": "🌐" },
    "india":
      {
        "area": "language-access",
        "access": "public_page",
        "languages": ["hi", "ta", "te", "bn", "mr", "kn", "gu", "ml", "pa"],
        "users": ["everyone"],
        "evidence": "https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai",
        "checked": "2026-12-19",
      },
  }
---

# Translate a government web page

## When to use

- "is site ko Hindi mein dikhao"
- "Translate this government PDF into Tamil"
- "ಈ ಸರ್ಕಾರಿ ಪುಟ ಕನ್ನಡದಲ್ಲಿ ಹೇಳಿ"

## What you need

The page link, or the PDF or text pasted in chat, and the target language. Ask for them if missing.

## Steps

1. If given a link, fetch the page with web_fetch. Only fetch government or official sites the user named; if the page needs a login, ask the user to paste the text instead.
2. Translate the main content into the target language yourself. Keep names, numbers, dates and amounts exactly as in the source.
3. For a long PDF, translate section by section and tell the user which part you are on.
4. Tell the user that Bhashini's browser extension and web translation at https://bhashini.gov.in can translate pages in their own browser. Using the Bhashini APIs needs Integrator registration (https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding); pricing and terms are not stated there, so say to check before commercial use. Do not enter keys for the user.
5. If the page is down or blocked, say so and ask for a saved copy or pasted text.

## Privacy

Do not keep fetched pages or the user's pasted text after the answer.

## Reply

Reply in the user's language (ask which one if unclear), short and plain. Put the key fact first, then the next action.
Give the translation first. Add one line: machine translation, check the original for dates, amounts and legal wording.

## Sources

https://bhashini.gov.in
https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding
