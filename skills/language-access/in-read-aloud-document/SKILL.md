---
name: in-read-aloud-document
description: Read a forwarded PDF, notice or photo aloud in your language as a voice message, with OCR then text to speech (read aloud, padh ke sunao).
homepage: https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding
metadata:
  {
    "openclaw": { "emoji": "🔊" },
    "india":
      {
        "area": "language-access",
        "access": "public_page",
        "languages": ["hi", "ta", "te", "bn", "mr", "kn", "gu", "ml", "pa"],
        "users": ["elders", "low-literacy-users", "rural", "women"],
        "evidence": "https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai",
        "checked": "2026-12-19",
      },
  }
---

# Read a document aloud

## When to use

- "Ye padh ke sunao"
- "இந்த கடிதத்தை படித்துக் காட்டுங்கள்"
- "Read this notice aloud in Hindi."

## What you need

The PDF, notice or photo, and the language for the voice. Ask for a clearer photo if text is blurry or cut off.

## Steps

1. Read the document with OCR. If it is long, say so and offer to read the key parts first (dates, amounts, what to do).
2. Translate to the user's language if asked, with the LLM or Bhashini (register as an Integrator at https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding; pricing and terms are not stated there, so check before commercial use). The page is public; use web_fetch only to read it.
3. Turn the text into speech with Bhashini text to speech, or the open AI4Bharat Indic-TTS if the user has it set up. Send it as a voice message in chat.
4. Split long text into short voice messages of about a minute each.
5. Also send the plain text so the user can check it. Read numbers, dates and amounts slowly and exactly as printed.
6. If speech is not available, say so and send the text only. Do not guess unreadable words.

## Privacy

Do not keep the document, its photo or any ID, phone or account numbers after answering. Show only the last four digits of any number back to the user.

## Reply

Send the voice message first, then the text. In text, one line: what the document is and any date or amount to act on.

## Sources

https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai
https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding
