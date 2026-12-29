# Editorial review: cohort E1 (24 posts, all read in full)

### Per-post table

| filename | grade | main weakness |
|---|---|---|
| 2026-07-18-ai-english-conversation-practice.md | D | Title says "Building"; nothing was built or measured. Pros/cons lists a reader could write from memory. |
| 2026-07-18-cloud-run-gemini-proxy.md | C | Never shows the actual error; the "problem" is four hypothetical bullets. No terms-of-service caveat. |
| 2026-07-18-durable-codebase-context-hermes-gitnexus-lsp.md | B | Good Node 24 / tree-sitter failure, buried in 3,100 words; same `mcp add` block printed twice. |
| 2026-07-18-hermes-remote-cloud-daily-routine.md | C | Tour of integrations; no real config, cron definition, or example of a briefing that was wrong. |
| 2026-07-18-read-only-cloud-kubernetes-access-for-hermes.md | A | None significant. Could show real `can-i --list` output. |
| 2026-07-19-rails-performance-from-the-metal-up-field-guide.md | B | Strongest reasoning in cohort, undermined by untraceable round metrics and one wrong delivery-semantics claim. |
| 2026-07-23-fixing-deterministic-rails-ci-spec-failures.md | B | Every code block is "pseudocode"; three endings in a row. |
| 2026-07-23-securing-hermes-agent-with-openshell.md | C | Describes a setup the author "would" build; only code is the vendor quickstart. |
| 2026-07-25-ai-pr-review-open-code-review.md | C | README walkthrough; no evidence the tool was run on a real PR. Sample results table is illustrative. |
| 2026-07-25-tightening-hermes-agent-security-for-local-sensitive-work.md | B | Watchdog, audit and "benchmark" are described, never shown. |
| 2026-07-27-voice-control-for-hermes-over-telegram.md | B | Webhook/port section is a detour from a long-polling setup; no latency numbers for `base` on CPU. |
| 2026-07-31-ai-artifacts-private-chat-sharing-security.md | C | Contains a leaked drafting line (see patterns). Otherwise B. |
| 2026-07-31-promoting-ai-workflows-into-commands.md | B | One idea stated four ways (diagram, pyramid, table, closing litany). |
| 2026-07-31-tightening-hermes-secrets-with-bitwarden.md | B | Omits the key caveat: an agent with shell access can read the bootstrap token and dump everything. |
| 2026-08-01-life-is-not-git-ai-memory-and-being-alive.md | C | Sincere, but the cadence is stacked one-line aphorisms; reads generated. |
| 2026-08-02-rebuilding-a-small-k3s-host-without-making-it-precious.md | B | Withholds everything actionable: no k3s config, no Longhorn values, no versions. |
| 2026-08-07-the-ci-failure-that-moved-every-rerun.md | A | Published fix may still have a hole for process 1 (see errors). |
| 2026-08-08-oracle-always-free-arm-downsize.md | B | A plan, not a result; no before/after memory. Arithmetic checks out. |
| 2026-08-09-golden-rules-for-cheaper-safer-llm-agents.md | C | Eleven maxims, one real anecdote; duplicates 07-31 promoting post. Weak for `start_here`. |
| 2026-08-09-loop-engineering-graph-engineering-and-llm-interaction.md | D | Pure taxonomy; no example, failure, or artifact. |
| 2026-08-10-agent-infrastructure-three-layer-surge.md | C | 读 README 的综述，没有上手；作者自己也说"不一定会采用"。 |
| 2026-08-10-vm-security-tightening.md | A | Exposure never confirmed from outside; firewall claim incomplete for Docker ports. |
| 2026-08-12-libvips-ubuntu-build-mismatch.md | B | Real incident rewritten as impersonal docs; verification blocks repeated four times. |
| 2026-08-12-orchestrating-hermes-with-local-gemma.md | C | Recommends local Gemma for upgrades on the basis of a 7-prompt classification test; no upgrade run shown. |

### Recurring patterns

1. **Written from intention, not from having done it** (~7 posts). Conditional mood throughout; reader cannot tell what ran.
   "If I were building a secure Hermes profile from scratch, I would start with almost nothing." (securing-hermes-agent-with-openshell)
2. **Sanitized until not reproducible** (~9). Anonymizing identifiers is fine; these also remove config, versions, and output.
   "The useful part is the shape of the work, not the address of the box." (rebuilding-a-small-k3s-host)
3. **Aphorism cadence** (~18): one-sentence paragraphs, "not X, it is Y", "That matters.", and "boring" as a virtue word (35 uses across 15 posts).
   "That is the point. It is also the risk." (securing-hermes-agent-with-openshell)
4. **Same thesis republished** (~6): the memory/skill/script/cron layer table appears nearly verbatim in five posts.
   "LLM for judgment. Scripts for repetition." (golden-rules)
5. **Stacked endings** (~12): checklist, then lessons, then a closing section restating both. Three posts end on a literal "Final thoughts".
   "For this kind of product, confidence is the real feature." (ai-english-conversation-practice)
6. **Verification asserted, not shown** (~8): expected output, hedged output, or prose where a paste should be.
   "A healthy setup should look conceptually like this:" (tightening-hermes-secrets-with-bitwarden)
7. **Untraceable numbers and anecdotes** (~3). Conflicts with the repo's own "never invent metrics" rule unless sourced.
   "p50 on that endpoint dropped from 180ms to 45ms with no configuration change anywhere" (rails-performance)
8. **Drafting leftovers** (~5): "The user asked me to write about this partly because of the leakage around Claude" (ai-artifacts). Also `$HOME/public_html/my-rails-app` beside placeholders (gemma), `/home/ubuntu/...` paths and `/rex_preflight` (promoting), a real spec filename (libvips).

### Suspected technical errors or stale claims

- **rails-performance**: "you take on at-least-once delivery semantics". `LPOP` then `insert_all` is at-most-once: a crash after the pop loses the batch. High.
- **rails-performance**: "3.3 shipped an optional pure-mark-and-sweep mode". I do not recognize this feature. Medium.
- **rails-performance**: `LD_PRELOAD=/usr/lib/x86_64-linux-gnu/libjemalloc.so.2` breaks on ARM64, which the author runs elsewhere. High.
- **libvips**: `Vips::LIBRARY_VERSION >= "8.13"` is a string comparison; "8.9" passes. Use `Gem::Version`. High.
- **libvips**: adding `/etc/ld.so.conf.d/usr-local-lib.conf`. Ubuntu already lists `/usr/local/lib` (libc.conf); with `--libdir=lib`, `ldconfig` is enough, so the LD_LIBRARY_PATH section contradicts the build flags. Medium-high.
- **ci-failure-that-moved**: under `parallel_tests` the first process has `TEST_ENV_NUMBER=""`, so its PATH is the shared `tmp/downloads`, and its `rm_r` on "everything in" that folder would remove `process_2..7`. High on the env value, medium on the effect (helper body not shown).
- **vm-security**: "There was no host firewall" as a cause, and INPUT drops as the fix. Docker-published ports are DNATed through FORWARD/DOCKER-USER and bypass INPUT and ufw, so a host firewall would not have closed them. Medium-high. Also `iptables -A` appends after any existing REJECT rule; Oracle Ubuntu images ship one (inferred that this is the Oracle host). Low.
- **ai-pr-review**: `uses: alibaba/open-code-review@main` with LLM secrets, in a post that advises narrow permissions. Pin a SHA. High.
- **gemma**: `yarn upgrade-interactive --latest` and `yarn check --integrity` are Yarn 1 only. High.
- **cloud-run**: `--set-env-vars GEMINI_API_KEY=...` puts the key in revision config; Secret Manager is the standard path. No mention that routing around a region restriction may breach provider terms. Medium.
- **Not verifiable by me** (after my knowledge cutoff or unknown): the July 2026 Claude share-link indexing reports, Oracle's 1,500 OCPU-hour limit, `cloudflare/computer`, `prime-agent`, OpenShell and OpenCodeReview CLI flags.

### Overlap clusters

- **Layer taxonomy**: promoting-ai-workflows, golden-rules, loop-engineering, three-layer-surge (zh), closing sections of durable-codebase-context and gemma. Merge into one.
- **Hermes hardening**: openshell, tightening-local-sensitive, bitwarden, read-only-k8s, vm-security (Fix 5 repeats tightening-local's allowlist change).
- **Rails CI flakes**: fixing-deterministic and ci-failure-that-moved (same lessons; the second is better).
- **Small host**: k3s rebuild, oracle downsize, vm-security (same must-run/on-demand/retired table in two).
- **Local model lane**: tightening-local-sensitive and gemma, with conflicting verdicts on local-model reliability.

### Best 3 / worst 5

Best:
- **ci-failure-that-moved-every-rerun**: real helper code, a mechanism, and a fix a reader can copy.
- **vm-security-tightening**: concrete finding, the Postgres existing-volume gotcha, proof-by-failing-login.
- **read-only-cloud-kubernetes-access**: accurate, scoped, says what it does not protect.

Worst:
- **loop-engineering-graph-engineering**: no content beyond vocabulary.
- **ai-english-conversation-practice**: speculation under a "Building" title.
- **golden-rules**: duplicate maxims, flagged `start_here`.
- **securing-hermes-agent-with-openshell**: security advice for a setup never run.
- **ai-artifacts-private-chat-sharing**: the leaked "user asked me" line is the single most damaging sentence in the cohort; fix today.
