---
name: in-overseas-job-agent-check
description: Check if an overseas recruiting agent is registered with the Protector of Emigrants and explain the risks (Dubai job, foreign agent, RA licence).
homepage: https://emigrate.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🌍", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "jobs-careers",
        "access": "browser_login",
        "languages": ["hi", "ml", "te", "pa"],
        "users": ["migrants", "workers"],
        "evidence": "https://www.etvbharat.com/en/state/cyber-gangs-exploit-job-market-telangana-police-warn-citizens-enn25102201235",
        "checked": "2026-12-19",
      },
  }
---

# Overseas job and agent check

## When to use

- "Dubai job ke liye agent registered hai?"
- "Is this recruiting agent genuine for Saudi jobs?"
- "Gulf visa ke liye agent paise maang raha hai"
- The user sends a related document, photo or message.

## What you need

The agent's name and address, the job offer or visa copy, the country and what the user has been asked to pay.
Ask for the agent's registration number if they gave one.

## Steps

1. Open https://emigrate.gov.in/ in the OpenClaw browser and look for a recruiting agent or RA lookup page. It was not confirmed that a public lookup exists, so if you find none, say so.
2. If a lookup exists, enter the agent's name or number and read the result: registered or not found.
3. If none exists, tell the user to ask the agent for a registration number and to ask the nearest Protector of Emigrants office, found on the emigrate site, to confirm it.
4. List the warning signs: payment demanded in cash, no written offer, visa on a 'visit' type, no contract.
5. Tell the user not to pay or hand over a passport until the agent is confirmed on the official site.
6. For a suspected fraud, point to https://cybercrime.gov.in/ for reports.
7. If a captcha or OTP appears, stop and ask the user to solve or type it themselves. If the page is down or has changed, say so, give the link and ask the user to try later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep passport numbers or visa copies. Show only the last four digits.

## Reply

Reply in the user's language. Verdict first (registered, not found, could not check), then the warning signs and the next step.

## Sources

https://emigrate.gov.in/
https://cybercrime.gov.in/
https://www.etvbharat.com/en/state/cyber-gangs-exploit-job-market-telangana-police-warn-citizens-enn25102201235
