# Handover: state and history of the project

Read this together with `CLAUDE.md` (the principles every session follows) and `README.md`
(how to run and read everything). This file records what was decided, why, where things
stand, and what to watch, so that any new session or Claude Project can continue without
losing anything. Last updated: 2026-12-29.

## Where everything lives

| What | Where |
|---|---|
| Code, rules (`core/`), docs, tests | this repository, `github.com/jowlis/absolute-truth` (public) |
| Public website | `docs/` in this repository, served by GitHub Pages at `jowlis.github.io/absolute-truth` |
| The truth team's data (findings, roadmap, cycles, transcripts) | `data/` (committed, public, needed by the cloud runs) |
| The resource team's work (proposals, transcripts, spending, owner inbox, `owner_notes.md`) | private repository `jowlis/absolute-truth-private`, cloned into `private/` (never in this repository) |
| API keys | the owner's `.env` (never committed) and GitHub Secrets for the cloud runs |
| Daily runs | GitHub Actions: `.github/workflows/truth-team.yml`, `resource-team.yml` |

## Status

- Phases 1-3 are built (loop and knowledge base; locked core; public website and owner
  dashboard). Then the two-team design and cloud runs were built (2026-11-24).
- By 2026-11-23 the truth team had run 14 cycles on the owner's computer (46 findings,
  self-corrections included). That data was committed on 2026-11-24, so the cloud continues
  from it.
- **Cloud runs are live (2026-11-24).** The owner approved constitution v3 and the core
  changes, committed `data/`, created the private repository, its token and the Secrets.
  The first cloud runs succeeded: truth team cycles 17-19, resource team, website rebuild.
  Cycle 17 superseded F0068 with F0070 (a Goedel formalization had been misattributed to
  Tarski's theorem). Cycle 19 did no work because every Gemini model answered 503.
  The resource team workflow was started twice by hand (16 seconds apart); both succeeded,
  so the private repository may hold duplicate entries from that day.
- Phases 4-6 (donations, human volunteer tasks, self-evolution) are NOT built. Don't start
  them until the owner says so.

### Waiting for the owner

- Nothing is required. Agreed plan (2026-11-24): let the daily runs go for about a week
  without new building, then decide on Phase 4 (donations). The resource team's proposals
  in the private repository are a starting point for that decision.
- The $20 per month stays unused while the free models work (owner agreed 2026-11-24).
  Using it needs billing with a provider, its key in GitHub Secrets, and the model's real
  price in `config.toml`; compare paid models (verified prices) after the stable week.

## Decisions and their reasons

- **The mission is fixed; the agents choose the path.** The owner never chooses topics.
- **Founder compensation: 1% of funds raised**, disclosed publicly (Phase 4).
- **Models: the best available free ones first** (owner's choice), paid ones as funds allow.
  The owner contributes **$20 per month**; nothing is spent yet because all models are free.
  Using the money needs billing with a provider and its prices in `config.toml`.
  The owner's Google AI Pro subscription does not include API access, but may include a
  monthly Google Cloud credit that can pay for API use: the amount was not checked yet.
- **Caps (core):** $2 per run, $5 per day, $20 per month; 50% of the month for each team.
- **Truth team:** Gemini (`gemini-3.8-flash`, backups 3.6 Flash and 3.5 Flash-Lite) and
  Nemotron 3.5 Super (NVIDIA, via NVIDIA's free API, backup Nemotron 3.5 Lightning).
  Nemotron 3 Ultra was the main model until Dec 28: NVIDIA answered 404 from Dec 24.
  Rejected along the way: OpenRouter free pool (overloaded, 429), Mistral API (no free plan
  anymore), Kimi K3.1 Pro on NVIDIA (queued for minutes). `run.py --ping` compares models.
- **Resource team:** Qwen 4 35B (Alibaba, via NVIDIA's free API) and Gemma 4 31B (Google,
  Gemini API; back since Dec 27). Step 5 Preview (StepFun) was model D Dec 22-27; NVIDIA
  answered 504 after 5 minutes even with the shorter prompt. MiniMax M3.1 Flash (Dec 21) and Step (from Dec 22) sent nothing for
  5 minutes on every worker request; model D's silence limit was raised to 15 minutes.
  Shared cause found on Dec 27: the resource worker's prompt had grown to ~108,000 characters,
  because findings flagged NEEDS REVIEW were exempt from `max_findings_chars` (68 flagged
  findings = 80,000 characters). The first failure (Dec 14) came when the prompt passed about
  60,000 characters. Since Dec 27 the limit holds for flagged findings in the resource team's
  prompts (they get at most half of it); the truth team still sees every flagged finding.
  Mistral Large 4 was used until NVIDIA removed it on 2026-12-16 (every
  resource run failed Dec 16-18). Gemma 4 31B (Gemini API) was used until 2026-12-21: from
  Dec 14 every Gemma request got "429 quota exceeded" at once, so no resource cycle was
  recorded Dec 14-20 (probably the prompt size above; not confirmed). Separate from the truth team
  at the owner's request; its work is private to the
  owner; it publishes only updates that pass a truth-team accuracy check.
- **Data was local** at first (owner's choice); it became public in the repository when the
  runs moved to the cloud, because everything in it was already on the website.
- **Runs in the cloud** daily. Gemini's free quota resets at midnight Pacific time
  (08:00 UTC in winter, 07:00 in summer; Gemini rate-limits page, checked 2026-11-30).
  Changed 2026-11-30 because GitHub started scheduled runs 6.5-10 hours late (truth runs
  scheduled 08:30 UTC began 17:00-18:45 UTC, in the US daytime when Gemini answered 503
  "high demand" more often). Now: the truth team is scheduled at 03:43 UTC (odd minute,
  off the busy top of the hour), so with that delay it usually begins around 10:00-14:00
  UTC; if GitHub ever starts it before 08:05 UTC it waits, so it never uses the previous
  day's quota. The resource team starts when the truth run ends (`workflow_run`), so
  truth always comes first; a backup schedule at 14:37 UTC runs it only if no resource
  run started in the last 20 hours (e.g. GitHub dropped the truth run).
  Changed 2026-12-07 after a check of the Actions history: GitHub gave no truth run on
  Nov 30 (the schedule change that morning skipped the day), started Dec 1's 18 hours late
  and Dec 2's 23 hours late (it appeared at 03:03 UTC on Dec 3). Now the truth team has a
  backup start at 07:13 UTC; whichever start comes first runs, and any scheduled start skips
  itself if a "Truth team run" commit exists since 08:00 UTC that day (one run per Gemini
  quota day). The resource team uses the same rule (a "Resource team run" commit in the
  private repository since the last 08:00 UTC reset) for its backup schedule and for
  starts after a truth run that skipped itself. Starting by hand always runs.
- **Website publishes everything the truth team does**, including full transcripts.
  Resource proposals are not published (they were briefly planned to be, then made private).
- **Resource proposals are answered in `owner_notes.md`** (private repository), section
  "Decisions on proposals", one line each: `- R0007: No - reason` (Yes / No / Later).
  The resource team sees each answer next to its proposal; `proposals.md` shows them too.
  The owner prefers not to edit this file by hand (2026-11-30): a Claude session asks in
  chat (YES / NO / LATER card), then writes the line and pushes it to the private repo.
  "Accepted" only means the team's own reviewer approved it; nothing builds a proposal
  automatically (constitution rule 10). Anything the owner says Yes to is built by a
  Claude session with the owner, through a pull request. First answers (2026-11-27):
  R0007 No (the publishing check already runs automatically), R0008 Yes to an RSS feed and
  Later for a custom domain, R0009 Later (mostly phase 4). 2026-11-30: R0002 Yes and
  R0010 Yes (same thing: an About / How this project works page; not built yet, show the
  owner a plan first; donation details wait for phase 4). Also 2026-11-30: R0001 No
  (replaced by R0006); R0003, R0004, R0005 Later (phases 4-5); R0006 Later until paid
  models are compared with verified prices (a Claude session owes the owner that
  comparison); R0011 Yes (sentence-by-sentence check of drafts); R0012 Later (after the
  About page; texts overclaimed "machine-verified"); R0013 Later; R0014 Yes (one update per
  cycle, limits section only from findings). All proposals up to R0014 are answered.
  2026-12-29: R0034 and R0035 Yes: the website gets an About page (it also covers R0002, R0010,
  R0015, R0019, R0020 and R0022) and a Corrections page (every superseded or refuted finding
  with its recorded reason). R0029, R0032, R0033 No (the site already has them); R0025, R0027
  Later. R0022's publishing steps must not be followed: they change the GitHub Pages settings.
  Same day: R0017 Yes (but "independent" and "cross-verified" are also banned words), R0030
  Yes, R0031 Yes (subject titles for updates); R0018, R0021, R0026, R0028 No; R0016, R0023,
  R0024 Later (when the owner announces the project). R0021's prices were not checked, so a
  Claude session still owes the comparison. All proposals up to R0035 are answered.
- **Licenses (owner's choice, 2026-12-29, from R0030):** texts and findings CC BY 4.0, code
  MIT, in the name of "the Absolute Truth project" (never the owner's name). Quotes from
  other sources are excluded. The website's "Cite and reuse" page explains it.
- **No public update has been published yet** (as of 2026-11-27): every article so far
  failed the truth team's accuracy check for overstating findings. That is the check working.
- **The owner prefers not to use PowerShell**: hence the dashboard and the cloud runs.

## Lessons learned (keep these in mind)

- Free tiers are unreliable: 503 "high demand", 429 quotas, 5-minute silences. The code
  retries, switches to same-lab backups, streams answers, and reuses replies after an
  interruption. Expect slow cycles (15-40 minutes).
- Gemini's Google Search grounding is not free on the free tier; web search switches itself
  off per run. Wikipedia, arXiv and the sandbox (numpy, scipy, sympy, mpmath) remain.
- Models put LaTeX backslashes in JSON; the parser repairs them. Long thinking can cut
  answers off: output limits are 16384 tokens and a report holds at most 8 claims.
- Reviewers once accepted claims they had just criticised; the verdict rules now forbid it.
- The agents spent cycles designing review rubrics the system already enforces; they are
  now told exactly how the system works.
- GitHub's scheduled runs can start many hours late or be dropped, and moving the minute
  does not change that much. Measure `created_at` in the Actions history before assuming
  a run time; the workflows are built to tolerate the delay.
- A test once approved the real core by accident; tests must never call the real
  `integrity.lock` (they use copies or stand-ins).

## Watch list (agent behaviour, not to be "fixed" by hand)

- F0009-F0015 are rubrics recorded as "verifiable" before the rule that proposals are
  conceptual; the agents may correct them through review. Never edit findings by hand.
- Several findings claim results were "mechanically verified in Lean 4, Coq, and
  Isabelle/HOL" without the agents being able to check; cycle 14 began re-examining this.
- Reviewers increasingly apply the agents' own rubric (F0012) to compute confidence.
- One run of 3 cycles used up to 54 of the 60 requests allowed per run.
- Resource team, early December: Gemma answers 503 once at the start of most runs, then
  429, and works after the 45-second retry: harmless. The real failures were Mistral
  (Dec 3: a reply cut off at the length limit, then "400 Invalid request" on the follow-up,
  probably because the cut-off reply was empty; Dec 4: thought for over 30 minutes twice
  and the job hit its 2-hour limit). Since 2026-12-07 an empty reply is never sent back
  empty, a refused follow-up ends only that stage, a model too slow twice in a row is given
  up for the run, and the run step stops after 150 minutes so saving always has time.
- Dec 20, 2026: NVIDIA refused Nemotron's first request with "400" (no reason given); the
  run stopped and the backup start skipped itself, so no truth cycle that day. Since
  2026-12-21 a refused request gets one more try, then the backup model; and a scheduled
  start counts the day as done only if a cycle was recorded in the database since 08:00 UTC
  (a failed run no longer blocks the backup start). Since Dec 27 a failed or interrupted
  cycle doesn't count either (`.github/cycles_since.py`), and a 404 ("model not found") is
  handled like a refusal: Nemotron Ultra answered 404 from Dec 24 although NVIDIA still listed
  it, and every truth run crashed; now Nemotron Super (backup) takes over.

## Ideas raised but not decided

- Privacy-friendly visitor counts for the resource team (the site has no tracking by choice).
- A custom domain for the website (about 10 euros a year).
- Letting the resource team change the website itself is Phase 6 (self-evolution).
