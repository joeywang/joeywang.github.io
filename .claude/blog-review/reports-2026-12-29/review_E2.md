# Review E2 (24 posts, all read in full)

### Per-post table

| File | Grade | Main weakness |
|---|---|---|
| 2026-08-12-portable-local-llm-benchmark | B | Real numbers, but the 7 prompts, checkers and `hermes-local` wrapper are never shown; single run; lede buried under setup |
| 2026-08-13-rails-lms-reliability-modernization | D | Bullet-list consulting pitch; no code, case, number or first-hand observation |
| 2026-08-14-codebase-memory-...-graft-graphify | C | README comparison; none of the three tools was installed or run ("I would try") |
| 2026-08-16-auditing-the-openvpn-guide-i-wrote | A | None of substance (one keepalive timing detail, below) |
| 2026-08-22-branching-lives-world-models | D | Speculative musing, no claim, no evidence; generic voice |
| 2026-08-22-hermes-openclaw-nanoclaw-zeroclaw-ironclaw | D | 4,000 words of README paraphrase plus checklists; nothing tested |
| 2026-08-24-when-the-report-button-... | B | Well sourced, but outside the author's lane; bold aphorisms and hedging |
| 2026-08-26-when-productivity-turns-against-its-purpose | D | Unsourced op-ed, interchangeable with a thousand others |
| 2026-08-30-ai-native-one-person-company-... | C | Plan with nothing built; two competing openings; ends in a list of future posts |
| 2026-09-01-when-a-green-deployment-still-serves-a-500 | B | Real incident but no timeline, duration or actual error text; drifts into CI levels |
| 2026-09-01-wordpress-security-incident-rebuild | C | Sanitized until no command, artifact or checklist remains; reads as epistemics about an incident |
| 2026-09-02-ci-gates-test-caches-code-graphs | B | Classifier and cache code not shown, no before/after CI times; second half speculative |
| 2026-09-08-google-oauth-redirect-uri-mismatch | C | Never says what the mismatched value was or which proxy setting fixed it; padded |
| 2026-09-27-sidekiq-queue-strategies | B | Sound but docs-level; no observed queue incident or metric |
| 2026-10-10-the-engineer-who-owns-the-outcome | C | Abstract essay on a hypothetical; "It is not X. It is Y." cadence |
| 2026-10-23-agentic-sdlc-approval-recovery-evidence | B | Sharp thinking, entirely proposals; dense |
| 2026-10-23-software-factory-evidence-first-zh | B | Same as EN; the Chinese reads naturally |
| 2026-10-23-software-factory-evidence-first | B | Design only; superseded piece by piece by the two posts that follow |
| 2026-10-30-ai-agent-development-runbook | B | Most usable of the trio, but the worked example is "illustrative", never run |
| 2026-12-03-why-we-dont-read-assembly | A | None; small experiment honestly bounded |
| 2026-12-10-choosing-local-models-and-agents | B | Strong open; harness half is all "I would"; model names and artifacts I could not verify |
| 2026-12-12-learning-mode-for-everyday-work | A | None |
| 2026-12-20-agent-sandbox-definition-of-done-zh | B | Same as EN |
| 2026-12-20-agent-sandbox-definition-of-done | B | Two projects and a vocabulary analogy interleaved; hard to follow which test belongs to what |

### Recurring patterns

1. **Publishing the design before the experiment (about 12 posts).** The posts say so themselves, repeatedly. "None of this is a finished product yet. It is a design hypothesis" (one-person-company). A reader finishes with no result to trust.
2. **Tool comparisons written from READMEs (3).** "This article is my current analysis based on our discussion, the architecture of my own Hermes setup, and the official project documentation" (hermes-openclaw). That line also leaks the chat origin, as does "The previous estimates I saw for monthly Spot VM cost" (one-person-company).
3. **Real work with the artifact withheld (about 6).** The incident, classifier or benchmark exists, but the reader gets a paraphrase. "The authentication proxy had another idea about its callback path." (oauth) is the entire root cause.
4. **"Not X, it is Y" and aphorism closers (about 15).** "The goal is not to defend legacy software. The goal is to make the next decision safer and more valuable." (rails-lms). In the Aug–Sep posts nearly every section ends on one.
5. **Disclaimer stacking (about 10).** Honest, but stated per paragraph it reads as defensive. "That is a trial budget, not a proven optimum." (runbook); the same caveat appears in both software-factory posts.
6. **Lists standing in for reasoning (about 7).** "Warning signs include:" followed by four bullets, five times over (rails-lms). Hermes-claw has roughly 45 bullet lists.
7. **Unexplained private names (about 7).** REX, Turtle, REDI, RE Agent Runtime, Company OS, Life OS, QMD, `hermes-local`. "following improvements I had already made in REX" (ci-gates).
8. **Generic essays outside the practitioner lane (3).** "There is something deeply unsettling about the current AI boom." (productivity).

### Suspected technical errors or stale claims

- **portable-local-llm-benchmark**: `lscpu | grep -E 'Architecture|Model name|CPU\\(s\\)'`. Inside single quotes the doubled backslash matches a literal backslash, so the `CPU(s)` line never matches. High.
- **auditing-the-openvpn-guide**: "With `keepalive 10 120` that is up to two and a half minutes." In server mode OpenVPN doubles the restart timeout to 240 s, so detection can take about four minutes. Medium.
- **green-deployment**: "a fast last line of defence between deployment and traffic". The gate runs after rollout, when ready pods already take traffic. Medium. Also `public/assets/manifest.json`: the Webpacker default is `public/packs/`, fine only if the output path was customized. Low.
- **ci-gates**: "The exact commit is part of the identity" against "find the previous failed RSpec result for the same branch". An exact key cannot match a new commit; the fallback lookup is unexplained. Green-deployment adds "allowed only when the context matches". Medium, internal inconsistency.
- **one-person-company**: links `/posts/orchestrating-hermes-local-gemma/`, but the post file is `...-orchestrating-hermes-with-local-gemma.md`. Probably a 404. Medium (inferred from the filename, not a build).
- **choosing-local-models**: Hermes docs cited at `hermesagent.com/docs`; every other post uses `hermes-agent.nousresearch.com/docs`. Medium. I could not verify the model names (Unsloth Flint, Qwen4 35B A3B, Muse Glimmer, Ternary Bonsai 2, Nemotron Bolt E4B) or the linked benchmark artifacts, which were not in my snapshot. Unsure.
- **sidekiq**: `queue: :important` is not among the four queues defined; "capsules" appears only in the closing line. `sidekiq.org/wiki/...` links should be checked, since the wiki lives on GitHub. Low.
- **report-button**: "In 2023, Amazon announced lawsuits against six fake-review brokers... Woorke". I could not verify the count or name. Unsure.

### Overlap clusters

- **Evidence-bound agent delivery**: software-factory (EN, ZH), agentic-sdlc, runbook, one-person-company, agent-sandbox (EN, ZH), assembly. Repeated in several: worktree is not a sandbox, two rework attempts, review bound to a SHA, the lost reply after a write, `approved: true`.
- **Hermes as control plane with risk tiers**: hermes-claw and one-person-company carry near-identical low/medium/high lists.
- **Risk-levelled CI and failure caching**: green-deployment (L0–L5) and ci-gates (L0–L3).
- **Local model selection**: portable-benchmark and choosing-local-models.
- **Code graphs**: codebase-memory and the second half of ci-gates.

### Best 3 / worst 5

Best:
- **auditing-the-openvpn-guide**: real commands, real wrong turns, self-correction; earns trust.
- **learning-mode-for-everyday-work**: one concrete example carries the argument; distinct voice; cited studies described accurately.
- **why-we-dont-read-assembly**: original framing and an experiment reported with its limits.

Worst:
- **rails-lms-reliability-modernization**: the consulting landing post is the least evidenced in the cohort.
- **when-productivity-turns-against-its-purpose**: unsourced opinion.
- **branching-lives-world-models**: no claim to deliver.
- **hermes-openclaw-nanoclaw-zeroclaw-ironclaw**: longest post, nothing run.
- **google-oauth-redirect-uri-mismatch**: a two-minute fix stretched over 1,100 words with the actual cause omitted.
