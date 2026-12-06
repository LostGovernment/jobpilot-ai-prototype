# JobPilot Quest: JobPilot AI Prototype

JobPilot AI is an AI agent that would turn LinkedIn Job Alerts into finished, tracked applications. This repository holds the clickable prototype for Team 1's final project in MSIS 521 at the UW Foster School of Business, presented as an 8-bit job quest.

**Team 1:** Ali Basbeth, Bernice Shen, Darshil Pandya, Parul Babu, Plamedie Mugu, Ritesh Samal

> Course prototype only. Not affiliated with or endorsed by LinkedIn. The demo member (Maya Torres) and the demo companies are fictional, and nothing is ever sent to an employer: every submission is simulated.

## Run it

* **Online:** open the GitHub Pages link for this repository.
* **Offline:** download `index.html` and open it in any modern browser. It is one self-contained file. The theme and fonts are built in, so it works without internet access in demo mode.

## The quest, tab by tab

| Tab | What it shows | Requirements covered |
| --- | --- | --- |
| 1 Character | Target roles (Mode 1), company watchlist (Mode 2), filters, salary deal-breaker, permission levels per role and per company, master resume, saved answers, self-identification presets | FR-1, FR-2, FR-4, FR-5, FR-10 |
| 2 Adventure Log | Pilot-Bot's step-by-step run log (plan, act, observe, decide, check) and the Daily Scroll digest | Agent workflow, FR-9.3 |
| 3 Quest Board | Matched jobs ranked by match points (0 to 100) with reasons and skill gaps; skipped jobs with reasons; deal-breaker jobs hidden behind a toggle | FR-3, FR-5, FR-6 |
| 4 The Forge | Tailored resume beside the master resume, the Fact-Checker "boss battle", cover letter, apply kit, resume download, and the "Did you apply?" handoff | FR-7, FR-8, NFR-1 |
| 5 Quest Log | Every saved job with its status, who submitted it, and the submission log; manual status changes; a simulated "time warp" for employer responses | FR-9, FR-11.9 |

### Stages and permission levels

Switch the **STAGE** at the top between **MVP** and **PHASE 2**.

| Level | What Pilot-Bot does | Stage |
| --- | --- | --- |
| Notify only | Finds, scores, and lists jobs. The member taps "I'm interested" to get a tailored resume. | MVP |
| Draft | Also tailors a resume (and a cover letter when required) for every job above the minimum score. | MVP |
| Auto-apply | Also submits through Easy Apply, only above the auto-apply score (default 80), within the daily cap (default 5) and per-company cap (default 2), with saved answers only, and never twice to one posting. Anything else goes to **Needs your input**. | Phase 2 |

In the MVP, Pilot-Bot never submits anything: the member applies on the company site and confirms with "Did you apply?". In Phase 2, auto-apply can be paused at any time.

### Job data

* **Demo data (default):** realistic postings from fictional companies. Works offline, which makes it reliable for a live class demo.
* **Live job boards (optional):** reads real postings from companies' public Greenhouse job boards (`boards-api.greenhouse.io`). The default boards are Stripe, Okta, and Reddit. A board that fails is retried once and then skipped. If none respond, the run falls back to demo data.

## How the agent logic works

The prototype uses transparent, rule-based logic in place of a language model, so it runs without an API key. Each part maps to a component in the team's proposal and requirements document:

* **Requirement extraction:** a skills taxonomy finds the skills each posting mentions, in the order they appear.
* **Match score (0 to 100):** skills covered (50%), title fit (15%), seniority fit (15%), experience fit (10%), and location fit (10%).
* **Tailoring with retrieval:** resume bullets are ranked by how many of the posting's skills they show, then reordered and trimmed for each job.
* **The Fact-Checker (evaluator-optimizer):** the first draft deliberately over-reaches, the way a language model draft can. The checker compares every skill, number, and years-of-experience claim with the master resume. It removes unsupported skills and regenerates the draft, then flags any claim it still cannot confirm for the member to fix.
* **Human oversight:** open questions, such as "Why do you want to work here?", are never answered by the agent.

## Repository layout

| Path | Purpose |
| --- | --- |
| `index.html` | The built, self-contained prototype (open this) |
| `src/app.html` | The source page: layout, styles, and all agent logic |
| `src/build.py` | Inlines the theme and fonts into `index.html` (`python src/build.py`) |
| `vendor/` | Third-party theme files with their licenses |

## Credits

* [NES.css](https://github.com/nostalgic-css/NES.css) v2.3.0 (core build), MIT License, by B.C.Rikko.
* [Press Start 2P](https://fonts.google.com/specimen/Press+Start+2P) and [VT323](https://fonts.google.com/specimen/VT323) fonts, SIL Open Font License 1.1, via Fontsource.
* Pixel sprites (Pilot-Bot and the Fact-Checker) are original to this project.
