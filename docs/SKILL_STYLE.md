# Skill style

Every skill in this pack is one everyday task for a person in India, written as an OpenClaw `SKILL.md`.
This file is the contract that `tools/validate.py`, `tools/generate.py` and human contributors all follow.

## Folder and name

A skill lives at `skills/<area>/<name>/SKILL.md`.
`<area>` is one of the catalog areas, such as `trains` or `state-kerala`.
`<name>` starts with `in-`, then a short task slug: `in-pnr-status`, `in-electricity-bill-explain`.
The prefix keeps the pack's skills apart from other ClawHub skills.
Names use lowercase letters, digits and hyphens, are at most 64 characters, and are unique across the whole pack.
The folder name equals `name`.

## Frontmatter

```yaml
---
name: in-pnr-status
description: Check an Indian Railways PNR, waitlist position and chance of confirmation (PNR status, WL, RAC, Tatkal).
homepage: https://www.indianrail.gov.in/enquiry/PNR/PnrEnquiry.html
metadata:
  {
    "openclaw": { "emoji": "🚆" },
    "india":
      {
        "area": "trains",
        "access": "public_page",
        "languages": ["hi", "en", "bn", "ta", "te", "mr"],
        "users": ["students", "salaried", "families"],
        "evidence": "https://example.org/source",
        "checked": "2026-12-19",
      },
  }
---
```

- `description` is one line under 160 characters.
  It says the task in plain English and ends with the Indian terms people search for, in brackets.
  OpenClaw's skill search is lexical, so these terms decide whether the skill is found.
- `homepage` is the official portal or API the skill relies on.
  Leave it out when the skill has no single official portal, for example reading a festival recipe; never point it at a news article or survey.
- `metadata.india.access` is one of:
  - `document`: works only from what the user sends (PDF, photo, SMS text, email, ticket).
  - `public_page`: reads a public page or open API with `web_fetch`; no login.
  - `browser_login`: uses the OpenClaw browser logged in as the user on the user's own machine.
  - `guide`: no route to act; the skill explains the steps and links, and reads any document the user sends.
- A `browser_login` skill adds `"requires": { "config": ["browser.enabled"] }` under `metadata.openclaw`.
- `languages` uses ISO 639-1 codes.
- `evidence` is the URL showing people need this task; `checked` is the date the portal details were last confirmed.

## Body

The body has these sections, in this order, with these exact headings.

1. `# <Title>`: the task in a few words.
2. `## When to use`: two to four example requests a real user would send, at least one in Hindi, Hinglish or the state's language.
3. `## What you need`: the inputs (PNR number, a photo of the bill, the user's login), and what to ask for if missing.
4. `## Steps`: numbered steps the agent follows.
   Name the exact portal page or API URL and the fields to read.
   Say what to do when the page is down, changed, or asks for a captcha.
5. `## Approval`: required for `browser_login` skills and any skill that fills a form.
   Use this rule word for word:
   "Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use."
6. `## Privacy`: what not to keep.
   Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
7. `## Reply`: how to answer.
   Reply in the user's language, short, with the key fact first (status, amount, due date), then the next action.
8. `## Sources`: the official links used, each on its own line.

## Rules for every skill

- Use only official or clearly reputable sources; no scraping of sites whose terms forbid it.
- Never invent a portal URL, helpline number, fee or deadline; when unsure, link the official page and say to check it.
- Do not give legal, medical or tax advice beyond explaining what a document says and what the official process is; point to the official helpline or a professional for decisions.
- Do not run shell commands built from user text.
- Keep the whole `SKILL.md` under 8 KB.
