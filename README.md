# JobPilot: JobPilot AI Prototype

JobPilot AI is an AI agent that would turn LinkedIn Job Alerts into finished, tracked applications, and give recruiters a fit-verified inbox in return. This repository holds the clickable prototype for Team 1's final project in MSIS 521 at the UW Foster School of Business. The design follows the team's "JobPilot AI: UI Screens" mockup.

**Team 1:** Ali Basbeth, Bernice Shen, Darshil Pandya, Parul Babu, Plamedie Mugu, Ritesh Samal

> Course concept only. Not affiliated with or endorsed by LinkedIn. In demo mode, every person, company, and posting is fictional. Nothing is ever sent to an employer: applications and status updates are simulated.

## Run it

* **Online:** open the GitHub Pages link for this repository.
* **Offline:** download `index.html` and open it in any modern browser. It is one self-contained file with the Inter font built in, so demo mode works without internet access.

## Screens

The dark strip at the top holds the **prototype controls**. They are for the demo and are not part of the product: switch between the job seeker and recruiter views, between the MVP and Phase 2, and between demo data and live job boards. You can also run the agent, open its step-by-step log, or reset.

### Job seeker (Maya Torres, fictional)

| Screen | What it shows |
| --- | --- |
| Jobs for you | The daily feed: matched jobs with a match score, what Maya has and is missing, and actions (Tailor resume, Review resume, View job, Not relevant). Side panels show target roles, watched companies, agent activity, and this week's totals. Skipped postings are listed with reasons. |
| Target roles | Roles with keywords and must-have skills, and **what the agent may do** for each role and each watched company: Notify me, Draft resumes, or Auto-apply (Phase 2). Also filters, the salary deal-breaker, the master resume, saved answers, self-identification presets, and the daily schedule. |
| Resumes | The job match and the tailored resume beside the master resume. The fact-checker flags any claim it cannot trace to the master resume, and applying is blocked until each flag is resolved. Also: revise ("Lead with Power BI"), download as PDF or Word, cover letter, apply kit, and the "Did you apply?" handoff. |
| Tracker | Every saved job with its status, application date, resume version, and next step. Includes a submission log for auto-applied jobs and CSV export. |

### Recruiter (Kim Morales at Northwind Retail, fictional)

| Screen | What it shows |
| --- | --- |
| Applicants | A fit-verified inbox for the Business Intelligence Analyst posting. Applicants are sorted by fit, every one is fact-checked, and each card shows evidence and gaps. When Maya applies in the job seeker view, she appears here. |
| Applicant | Requirement-by-requirement evidence and screening answers. Moving an applicant (for example, to Phone screen) **syncs to the candidate's tracker**. |
| Insights | Volume controls: minimum fit to apply, agent applications per day, and required screening answers. A chart of applicants by fit score shows how many are held back below the bar. |

### Permission levels and stages

| Level | What the agent does | Stage |
| --- | --- | --- |
| Notify me | Finds, scores, and lists jobs. Maya taps "Tailor resume" to get a resume. | MVP |
| Draft resumes | Also tailors a resume (and a cover letter when required) for every job above the minimum match. | MVP |
| Auto-apply | Also submits through Easy Apply. It applies only at or above the auto-apply score (default 80%), within the daily limit (default 5) and the per-company limit (default 2), and with saved answers only. It never applies twice to one posting. Anything else goes to **Needs your input**. | Phase 2 |

## How the agent logic works

The prototype uses transparent, rule-based logic in place of a language model, so it runs without an API key.

* **Requirement extraction:** a skills taxonomy finds the skills each posting mentions and separates required skills from preferred ones.
* **Match score (0 to 100%):** skills covered (50%), title fit (15%), seniority fit (15%), experience fit (10%), and location fit (10%).
* **Tailoring with retrieval:** resume bullets are ranked by how many of the posting's skills they show, then reordered and trimmed for each job.
* **Fact-checker (evaluator-optimizer):** the first draft deliberately over-reaches, the way a language model draft can. The checker compares every skill, number, and years-of-experience claim with the master resume. It removes unsupported skills and regenerates the draft, then flags any claim it still cannot confirm for the member to fix.
* **Live job boards (optional):** reads real postings from public Greenhouse job boards (Stripe, Okta, and Reddit by default). A board that fails is retried once and then skipped. If none respond, the run falls back to demo data.

## Repository layout

| Path | Purpose |
| --- | --- |
| `index.html` | The built, self-contained prototype (open this) |
| `src/app.html` | The source page: layout, styles, and all agent logic |
| `src/build.py` | Inlines the font into `index.html` (`python src/build.py`) |
| `vendor/fonts/` | Inter font and its license |

## Credits

* Visual design based on Team 1's "JobPilot AI: UI Screens" mockup.
* [Inter](https://github.com/rsms/inter) font, SIL Open Font License 1.1, via Fontsource.
