# openclaw-india

3,119 skills that teach [OpenClaw](https://github.com/openclaw/openclaw) everyday tasks for people in India.
Ask your assistant on Telegram "PNR 4521367890 ka status batao", forward it an electricity bill, or send a voice note in Tamil, and it knows which portal to open, which fields to read and when to stop and ask you.

Each skill is one task, such as checking a PNR, explaining an income tax notice, finding the day's mandi price or blocking a stolen phone on Sanchar Saathi.
The skills cover 30 national areas and 12 state groups, and each one links the evidence that people need it.

## What the skills do

Every skill gets its data in one of four ways, recorded as `metadata.india.access` in its `SKILL.md`:

| Access | Skills | How it works |
| --- | --- | --- |
| `browser_login` | 1,791 | Uses the OpenClaw browser on your own machine, logged in as you, on the official portal. |
| `document` | 1,153 | Reads what you send: a PDF, a photo, an SMS, an email, a ticket. |
| `public_page` | 111 | Reads a public page or open API, with no login. |
| `guide` | 64 | Explains the official process with links when there is no way to act for you. |

Skills that fill forms follow one rule, written into every one of them:
before pressing any button that submits, books, pays, files, cancels or sends, the assistant shows you exactly what it will submit and waits for an explicit yes.
It never enters a payment PIN or UPI PIN, and you type any OTP or captcha yourself.
Skills never keep full Aadhaar, PAN, bank account or card numbers.

The skills answer in your language through whichever model you have configured in OpenClaw.

## Install

You need OpenClaw running, with a chat channel such as Telegram set up.

```bash
git clone https://github.com/The-Thought-Magician/openclaw-india
cd openclaw-india
tools/install.sh --list                     # areas and skill counts
tools/install.sh --area trains --area upi-payments
tools/install.sh                            # everything
```

Skills are copied to `~/.openclaw/skills`; use `--dest` for another folder and `--dry-run` to preview.
The script never overwrites a skill folder it did not install.

OpenClaw loads at most 200 skills per folder by default.
To load the whole pack, raise the limits:

```bash
openclaw config set skills.limits.maxCandidatesPerRoot 5000
openclaw config set skills.limits.maxSkillsLoadedPerSource 5000
```

With thousands of skills, OpenClaw keeps only their names in the prompt and finds the right one with `skills_search`.
Every description ends with the terms people search for, such as `(PNR, WL, RAC, Tatkal)`, so search finds it.

Browser skills need the OpenClaw browser enabled (`browser.enabled`).

## Install from ClawHub

ClawHub limits new skills per day, so the pack is also published as 42 area bundles, one per area folder, named `in-<area>`.
Each bundle is one skill: an index of its tasks, with the full task files under `references/`.
The agent reads the index, then opens only the task file that matches the request.
Install one with the OpenClaw CLI, using the owner shown in the ClawHub search result:

```bash
openclaw skills search "india trains"
openclaw skills install @owner/in-trains
```

The bundles are built by `python3 tools/bundle.py` into `bundles/`.
The install script above still installs all the single skills.

## Areas

| National area | Skills | National area | Skills |
| --- | --- | --- | --- |
| civic-complaints | 81 | legal-police | 71 |
| credit-insurance | 80 | local-environment | 78 |
| employment-labour | 59 | medicines-diagnostics | 65 |
| family-elders | 78 | nri | 75 |
| farming | 65 | pilgrimage-religion | 67 |
| festivals-culture | 63 | road-air-transport | 55 |
| health-care | 66 | scams-safety | 73 |
| higher-education | 75 | school-education | 72 |
| housing-property | 76 | shopping | 66 |
| identity-docs | 73 | small-business | 88 |
| income-tax | 67 | telecom | 58 |
| investments | 81 | trains | 55 |
| jobs-careers | 76 | upi-payments | 65 |
| language-access | 79 | utilities | 83 |
| welfare-schemes | 72 | vehicles | 71 |

| State group | Skills | State group | Skills |
| --- | --- | --- | --- |
| state-ap-telangana | 73 | state-maharashtra | 84 |
| state-bihar-jharkhand | 63 | state-mp-chhattisgarh | 94 |
| state-delhi-punjab-haryana | 96 | state-rajasthan | 90 |
| state-gujarat | 71 | state-tamil-nadu | 87 |
| state-karnataka | 96 | state-up | 85 |
| state-kerala | 80 | state-west-bengal-odisha | 67 |

The full list, with the task, access route, user groups, languages and evidence for each skill, is in [catalog/catalog.md](catalog/catalog.md).

## How the skills were made

1. Research agents listed everyday tasks in each area and state, with a source showing the need and the portal or document each task uses.
2. A second agent per area checked those sources, fixed wrong access routes and removed duplicates.
3. Each catalog entry was written as a `SKILL.md` that follows [docs/SKILL_STYLE.md](docs/SKILL_STYLE.md), then checked by `tools/validate.py`.

The catalog is a starting point, not a guarantee.
Portals change, and many evidence links are news reports or forum threads; `catalog/catalog.md` marks evidence as strong, medium or weak.
If a skill sends you to a page that has moved, please open an issue or a pull request.

## Add or change a skill

Read [CONTRIBUTING.md](CONTRIBUTING.md).
In short: write `skills/<area>/in-<task>/SKILL.md` following the style guide, run `python3 tools/validate.py`, and open a pull request.

To draft skills from new catalog entries with a model:

```bash
OI_PROVIDER=anthropic ANTHROPIC_API_KEY=... python3 tools/generate.py --area trains --limit 5
OI_PROVIDER=openai OPENAI_API_KEY=... OI_MODEL=... python3 tools/generate.py --only trains.pnr-status
```

The generator writes only skills that pass the validator, after one repair attempt.

## License

MIT.
