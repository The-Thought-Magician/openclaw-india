---
name: in-ipc-to-bns
description: Map an old IPC, CrPC or Evidence Act section to the new BNS, BNSS or BSA section (IPC 420, section change, new criminal laws, BNS)
homepage: https://www.mha.gov.in/en/commoncontent/new-criminal-laws
metadata:
  {
    "openclaw": {
      "emoji": "📚"
    },
    "india": {
      "area": "legal-police",
      "access": "document",
      "languages": [
        "en",
        "hi"
      ],
      "users": [
        "journalists",
        "lawyers",
        "police",
        "students"
      ],
      "evidence": "https://www.mha.gov.in/en/commoncontent/new-criminal-laws",
      "checked": "2026-12-19"
    }
  }
---

# Old IPC to new BNS section

## When to use

- "IPC 420 ab BNS mein kaun si hai?"
- "Which BNSS section replaces CrPC 154?"
- "BNS mein dhara 302 ka naya number kya hai?"

## What you need

The old section number and which Act it belongs to (IPC, CrPC or Evidence Act).
If the user does not say which Act, ask.

## Steps

1. Ask for the old section and Act. IPC maps to BNS, CrPC to BNSS and the Indian Evidence Act to BSA.
2. Look up the section in the comparison tables on the MHA new criminal laws page. There is no public API, so read the table or the PDF the user sends. Do not answer from memory when the table cannot be read.
3. Give the new section number and a one-line description. Say if the section was merged, split, renumbered or dropped, and whether the punishment changed, only if the table shows it.
4. If the table is not available, say the mapping could not be confirmed and link the MHA page.
5. If the user sends an old FIR or charge sheet with IPC sections, read each section and map them one by one.
6. Remind that offences committed before the new laws came into force are still tried under the old law; the user should confirm which law applies to their case with a lawyer.

## Privacy

Do not keep the FIR or case details after the chat.

## Reply

Reply in the user's language. Start with the mapping as a one-line table: old section, new section. Then any change in wording or punishment. This is information about the official process, not legal advice; for a decision, point to the DLSA, NALSA or a lawyer.

## Sources

https://www.mha.gov.in/en/commoncontent/new-criminal-laws
