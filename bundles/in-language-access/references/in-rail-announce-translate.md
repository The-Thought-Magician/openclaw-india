---
name: in-rail-announce-translate
description: Translate a railway station sign or announcement audio into your language so you know your train and platform (station announcement, platform, train late).
homepage: https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding
metadata:
  {
    "openclaw": { "emoji": "🚉" },
    "india":
      {
        "area": "language-access",
        "access": "document",
        "languages": ["hi", "ta", "te", "bn", "mr", "kn", "gu", "ml", "pa"],
        "users": ["elders", "travellers"],
        "evidence": "https://pib.gov.in/PressReleasePage.aspx?PRID=2093333",
        "checked": "2026-12-19",
      },
  }
---

# Translate railway and station announcements

## When to use

- "Announcement kya hai?"
- "Ye platform ka board kya bol raha hai?"
- "What did the announcement say about my train?"

## What you need

A short audio clip (about 10 to 20 seconds) or a photo of the sign or board. Ask for the train number or name so you can match it, and the language the user wants.

## Steps

1. For audio, transcribe the clip with Bhashini speech to text if keys are set up (see https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding); otherwise use the LLM if it can handle audio. Station noise is common; mark any unclear word as unclear.
2. For a photo of a sign, read it with OCR.
3. Translate to the user's language. Pull out the train number, name, platform number, delay or cancellation, and the time.
4. If the train named is not the user's, say so. If the user is unsure, say to check the display board or ask a railway staff member.
5. For live running status or PNR, use the other skills in this pack (in-pnr-status) or the official sites https://enquiry.indianrail.gov.in if the user gives the train; check the page for current options.
6. Never tell the user to board a different train or move on only from an unclear clip; ask them to confirm with the board or staff.

## Privacy

Do not keep the audio or photo after answering.

## Reply

Reply in the user's language, short. First line: train, platform and delay or change. Then what to do. Say if the clip was unclear.

## Sources

https://pib.gov.in/PressReleasePage.aspx?PRID=2093333
https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding
