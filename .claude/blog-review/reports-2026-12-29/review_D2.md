# Review D2 (25 posts, all read in full)

### Per-post table
`2026-03-02-ai-era-developer-role-coder-to-architect.md | D | generic career essay, no first-hand evidence`
`2026-03-03-one-person-company-ai-force-multiplier.md | D | assertion only, no founder experience or numbers`
`2026-03-04-ai-employees-digital-workforce.md | D | undefined AIEmployee pseudo-code stands in for evidence`
`2026-03-04-openhands-auto-ai-agent-development.md | D | anecdotes and metrics read as invented; guard script is wrong`
`2026-03-04-sentry-github-issue-integration.md | C | one unexplained fix (reinstall), stated three times`
`2026-03-05-intelligent-applications-personal-os-future.md | D | futurism plus 170 lines of non-runnable "Python"`
`2026-03-12-git-worktree-parallel-ai-development.md | B | no observed failure; DATABASE_URL advice has a trap`
`2026-03-12-mcp-skills-agents-rulesets-hooks.md | C | taxonomy, no real config; same five-item list about six times`
`2026-03-13-gcp-controlled-share.md | B | never says how users open the file; signed URLs ignored`
`2026-03-16-subagents-in-codex.md | B | 2,500 words, one idea, nothing Codex-specific`
`2026-04-05-rails-cache-queue-session.md | D | three of four code blocks defective; title promises HA`
`2026-04-06-incus-vs-docker.md | C | docs cheat sheet, no usage experience`
`2026-04-07-token-saving.md | C | listicle, unsourced percentages, MCP misdescribed`
`2026-04-08-rag-hub.md | C | "we built" with no config, numbers, or failures`
`2026-04-09-code-agent.md | B | promised "state machine" never shown; three root causes for one symptom`
`2026-04-13-lm-studio-gemma4.md | C | KV-cache point made five times; no actual setting values`
`2026-04-16-llm-agent-building.md | B | clean explainer, but retells code-agent`
`2026-04-21-agent-debugging-puzzles.md | C | 800-word idea at 3,100 words; hypothetical, admits a "fake trace"`
`2026-04-21-lm-studio-local-agent-runbook.md | B | runbook without the setting values; duplicates 04-13`
`2026-05-29-production-ruby-debugging-guide.md | D | dangerous signal advice, fabricated output, chat artifact`
`2026-06-01-turbo-upgrade-article.md | B | contradicts itself on who found the bug; filler "Performance" section`
`2026-06-20-cancelling-with-recovery.md | B | no first-hand detail; fix oversold`
`2026-06-21-backup-postgres-on-replica.md | C | two core mechanisms explained wrongly`
`2026-06-27-zombie-replica.md | D | invalid detection SQL, unsafe auto-wipe, no replication slots`
`2026-06-28-the-callback-that-duplicated-a-database.md | A | last 900 words (prevention bullets, AI section) dilute it`

### Recurring patterns
1. **Illustrative scenarios written as observed results** (~8). "**Result:** Found that `DATABASE_URL` in `.env` was pointing to the wrong RDS instance." (ruby-debugging). Openhands: "retried 47 times... Cost: $47"; $120/week ÷ 6h equals the quoted $20/hour exactly. Zombie-replica's sample log is dated 2026-07-05, after the 06-27 publish date.
2. **Code that was never run** (~9). "`self.queue_adapter = begin Sidekiq.redis(&:ping)`" (rails-cache) evaluates once at boot. See errors below.
3. **Generation residue in published text** (~8). "*(Continuing in next message due to length...)*" (ruby-debugging). A stray `</content>` line ends six posts (personal-os, gcp, rails-cache, incus, token-saving, rag-hub). Openhands lists "(does not work)" items under "What Actually Works Well".
4. **Thesis with no checkable artifact** (~9). "That turned what would have been a sizeable monthly prompt bill into pennies." (rag-hub). Subagents shows no Codex session or config.
5. **One idea restated until long** (~8). Checklist, "what I would do first", and "final takeaway" repeat one list. "send `hello` / send `hello again`" appears three times (agent-debugging-puzzles).
6. **Cadence tics** (~10). "That distinction matters." (subagents, mcp, llm-agent-building, puzzles); "not glamorous" variants; "actually" in six openhands headings.
7. **Standard alternative or "when not to" missing** (~7). Zombie-replica omits slots, gcp omits signed URLs, rails-cache omits Sentinel; "the quiet, error-free default" (cancelling-with-recovery).
8. **Docs-level bullet fragments** (~6). "- lower cost - faster execution - less unpredictability" (mcp).

### Suspected technical errors or stale claims
- ruby-debugging: "SIGUSR1 | No default handler (safe to override) | ✅ Yes". Ruby's default terminates the process; Puma uses USR1/USR2 for restarts; nothing dumps threads. High.
- ruby-debugging: `Rails.logger.info` and `connection_pool.stat` inside `Signal.trap` raise ThreadError (mutex in trap context). High.
- ruby-debugging: `rbspy snapshot` shown with "% self % total" (that is `record` output). High. "debug container is removed automatically": ephemeral containers persist. High. `--set-resource-limits` does not exist. High. "`[lock_a, lock_b].sort_by(&:object_id).each { |lock| lock.synchronize`" never holds both locks. High.
- zombie-replica: "`FROM pg_stat_wal_receiver()`" is a view, not a function. High. Zero receivers also occurs during archive recovery or a primary outage, so the script would wipe good replicas. High. "`failover: pvc: delete`": I do not believe Kubegres has this. Medium.
- rails-cache: adapter chosen once at class load. High. "`MEMORY USAGE {} | paste - -`" pairs two sizes, not key and size. High.
- openhands: "`grep -q '"version"'`" only detects the package's own version line, not dependency changes. High.
- backup-on-replica: "feedback message reaches the primary too late" and slot cost described as "old WAL data" (the cost is held-back vacuum). Medium.
- cancelling-with-recovery: `statement_timeout` does not stop idle-in-transaction sessions holding xmin. Medium.
- worktree: exported `DATABASE_URL` also applies to test runs; `TEST_DATABASE_URL` is not a Rails convention. Medium.
- callback: "cycle 10: 12,800 → 25,600" should be 25,600 → 51,200. High. Lesson 1 says do not override the callback, yet the fix keeps the override.
- turbo: buttons "never enabled", yet the old test's `click_on 'Submit'` "passed the whole time". Medium.
- token-saving: "An MCP server sitting between the agent and the model". Medium.
- code-agent: "`llama.cpp`... raw model inference and nothing else" (llama-server has tool calling). Medium, stale.
- incus: "`incus restore`" (I believe `incus snapshot restore`); `--vm` called "MicroVM". Low-medium.

### Overlap clusters
- **Local agent loop**: code-agent, llm-agent-building, lm-studio-gemma4, lm-studio-local-agent-runbook, agent-debugging-puzzles. Same anecdote, loop, and KV-cache error; could be two posts.
- **Replica recovery conflict**: cancelling-with-recovery, backup-postgres-on-replica. Same error and explanation, no cross-link.
- **LLM-era series**: ai-era-developer, one-person-company, ai-employees, personal-os.

### Best 3 / worst 5
Best:
- the-callback-that-duplicated-a-database: real incident traced to Rails internals, honest about the wrong suspect.
- turbo-upgrade-article: real before/after code and a checkable trap.
- git-worktree-parallel-ai-development: the runtime-isolation section adds something other guides lack.

Worst:
- production-ruby-debugging-guide: following it mid-incident can restart Puma; chat artifact in the body.
- openhands-auto-ai-agent-development: invented feel undermines trust in the whole blog.
- zombie-replica: publishes a PVC-deleting script built on invalid SQL.
- rails-cache-queue-session: broken code under a misleading title.
- ai-employees-digital-workforce: stands for the four series essays; nothing a peer could learn.

Inferred, not verified against sources: the Kubegres field, Incus details, and every "reads invented" judgment (based on internal evidence only).
