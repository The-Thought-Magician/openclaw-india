---
name: in-farmer-scheme-answers
description: Answer farmer questions on PM-Kisan, crop insurance and subsidies in your language, text or voice (PM Kisan kist, PMFBY, fasal bima).
homepage: https://pmkisan.gov.in
metadata:
  {
    "openclaw": { "emoji": "🧑‍🌾" },
    "india":
      {
        "area": "language-access",
        "access": "document",
        "languages": ["hi", "ta", "te", "bn", "mr", "kn", "gu", "ml", "pa"],
        "users": ["farmers"],
        "evidence": "https://news.microsoft.com/source/asia/features/with-help-from-next-generation-ai-indian-villagers-gain-easier-access-to-government-services/",
        "checked": "2026-12-19",
      },
  }
---

# Answer scheme questions for farmers

## When to use

- "PM Kisan ki kist kab aayegi?"
- "Fasal bima ke liye kya karna hota hai?"
- "What documents do I need for crop insurance?"

## What you need

The question as text or a voice note, and the state if it matters. For a personal status check, the user must enter their own details on the official page; do not ask for Aadhaar in chat.

## Steps

1. Identify the scheme: PM-Kisan (https://pmkisan.gov.in) or crop insurance PMFBY (https://pmfby.gov.in). If the user names a state subsidy, ask the scheme name and state.
2. The scheme pages have no open API. Open the page with web_fetch for general rules; the checker could not reach pmkisan.gov.in, so if the fetch fails say the page is down and try later.
3. For instalment dates, amounts and eligibility, quote only what the official page shows today. If it does not show them, say to check the page; do not give a date or amount from memory.
4. For status, tell the user to open the "Know your status" or beneficiary status option on the official page and enter their own details. Do not enter them for the user.
5. For voice: if the user sends a voice note, transcribe it with Bhashini speech to text if keys are set up (https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding), then answer in the user's language, and offer a voice reply.
6. For rejection or non-payment, explain common reasons the page lists and tell the user to contact the local agriculture office; give a helpline only if the official page shows it.

## Privacy

Do not keep Aadhaar, bank, mobile or land numbers. Show only the last four digits back.

## Reply

Reply in the user's language, short and plain. First line: the answer. Then what to do next and the official link.

## Sources

https://pmkisan.gov.in
https://pmfby.gov.in
https://news.microsoft.com/source/asia/features/with-help-from-next-generation-ai-indian-villagers-gain-easier-access-to-government-services/
https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding
