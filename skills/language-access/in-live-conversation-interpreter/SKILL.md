---
name: in-live-conversation-interpreter
description: Interpret a conversation turn by turn between your language and another, such as with a doctor, landlord or shopkeeper (translate, interpreter).
homepage: https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding
metadata:
  {
    "openclaw": { "emoji": "🗣️" },
    "india":
      {
        "area": "language-access",
        "access": "public_page",
        "languages": ["hi", "ta", "te", "bn", "mr", "kn", "gu", "ml", "pa"],
        "users": ["migrant-workers", "travellers"],
        "evidence": "https://pib.gov.in/PressReleasePage.aspx?PRID=2093333",
        "checked": "2026-12-19",
      },
  }
---

# Interpret a conversation

## When to use

- "Main Tamil bolta hoon, doctor Hindi bolta hai, translate karo"
- "Mujhe landlord se baat karni hai, Kannada mein"
- "Translate between Bengali and Hindi for me."

## What you need

The two languages, who is speaking in each, and the setting (doctor, landlord, shop). Then each turn as text or a voice note.

## Steps

1. Confirm the two languages and say who speaks which. Ask the user to send one short turn at a time.
2. For text, translate each turn into the other language right away, in the same voice (I, you).
3. For a voice note, transcribe it with Bhashini speech to text and translate with Bhashini or an LLM. Bhashini keys are set up by registering as an Integrator at https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding; pricing is not stated on that page, so check before commercial use. The page is public; use web_fetch only to read it.
4. If you cannot keep up, an LLM can do the language step instead. If a transcript is unclear, ask the speaker to repeat.
5. Keep medical, money and legal words exact. If a term has no clear match, give it as written and a short explanation.
6. If the setting is serious (medical consent, legal papers), say that a trained interpreter or the doctor's own staff should confirm the key points.

## Privacy

Do not keep the conversation after it ends.

## Reply

Give only the translation in each turn, with the target language label. Add a note only if a word was unclear.

## Sources

https://pib.gov.in/PressReleasePage.aspx?PRID=2093333
https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding
