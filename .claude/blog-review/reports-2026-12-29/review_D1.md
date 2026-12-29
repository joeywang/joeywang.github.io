# Review D1 (24 posts, all read in full)

Checked online today: Alpine package index, Oracle SPF docs, `stg export` man page. Other findings are from reading; "inferred" means from my own knowledge, not run.

### Per-post table

| File | Grade | Main weakness |
|---|---|---|
| 2026-01-01-kube-node-upgrade-v2.md | C | Step order cannot work; no observed output |
| 2026-01-01-optimize-1c1g.md | C | Settings checklist, no before/after; disables security updates uncaveated |
| 2026-01-02-blog-websiste-techstack.md | D | Pros/cons listicle, nothing measured |
| 2026-01-02-stacked-git-worklflow.md | D | Core commands wrong; before/after diagram identical |
| 2026-01-03-smtp-oci.md | B | Actionable, but SPF record wrong; no real logs |
| 2026-01-05-who-I-am.md | D | Chat residue; off-topic |
| 2026-01-06-baoshan-driver.md | C | Never states case facts, verdict or statute |
| 2026-01-06-second-me.md | D | Duplicate of who-I-am and second-me2 |
| 2026-01-06-second-me2.md | C | Three chat "续" continuations stitched together |
| 2026-01-17-my-hero.md | D | Disputed history as fact; chatbot appendix; two conclusions |
| 2026-01-19-timezone-patch.md | C | Named package not in Alpine; test is vacuous |
| 2026-01-20-redis-cleanup.md | D | Several wrong commands, two dangerous |
| 2026-01-21-cache-check.md | C | No sample output; grades the charger, not the cable; slug says "cache-check" |
| 2026-01-21-vite-pnpm-migration.md | B | Real failures, but no config shown; benefits unmeasured |
| 2026-01-25-type-or-id-mysql.md | D | Premise wrong for equality lookups; no EXPLAIN |
| 2026-02-05-faster-rails-docker-feedback-loop.md | B | Lock does not work across containers; no timings |
| 2026-02-22-what-is-llm-nature-of-language-models.md | C | Textbook primer; contested claims stated flatly |
| 2026-02-23-generalization-why-ai-looks-smart.md | C | Invented "zones" and untested failure examples |
| 2026-02-24-llm-strengths-and-limitations-framework.md | C | 2022-era claims; "reliable" example is `exec()` of model output |
| 2026-02-25-ai-application-architecture-llm-memory-tools.md | C | Skeleton classes that would not run; it is the `start_here` post |
| 2026-02-26-why-ai-applications-are-ecosystems.md | C | Admits its examples are hypothetical |
| 2026-02-27-context-engineering-new-software-engineering.md | C | Repeats post 4; omits caching, compaction, tool results |
| 2026-02-28-logic-driven-to-context-driven-software.md | C | Generic skills list; buggy examples |
| 2026-03-01-ai-impact-software-development-lifecycle.md | D | Six prompt-wrapper classes plus "still need human judgment" |

### Recurring patterns

1. **Commands and code never run (about 10 posts).** `stg export --commit` (stacked-git-worklflow).
2. **"Production-tested" with no observed evidence (about 14).** No output, timings, versions or incident. "Memory saved: 100-200MB." (optimize-1c1g).
3. **Hypotheticals standing in for experience (all 8 LLM posts).** "Here's a hypothetical to make that concrete, not a reported case" (ecosystems).
4. **Docs-level listicle, no decision under constraint (about 12).** "Final architecture decisions (still need human judgment)" (ai-impact-sdlc).
5. **Dangerous advice without a caveat (4).** `maxmemory-policy allkeys-lru` in a Sidekiq post (redis-cleanup).
6. **Aphorism endings, "not X, it's Y" rhythm (about 15).** "Don't just fix the error, fix the architecture." (timezone-patch).
7. **Chat-transcript residue (4 Chinese posts).** "这就是你所说的'范畴位置与决策权定义人生'" (who-I-am).
8. **Series contradiction and repetition.** Post 1 description: "not databases or reasoning engines"; post 3 heading: "LLMs as Reasoning Engines, Not Calculators".

### Suspected technical errors or stale claims

- kube-node-upgrade-v2: green pool created at 1.35 in Step 1, control plane upgraded in Step 6; GKE nodes cannot be newer than the control plane. High.
- stacked-git: `stg export --commit` does not exist (checked; it is `stg commit`). High. `stg float refactor-api` moves a patch to the top, the opposite of "should have happened first". High.
- smtp-oci: `include:spf.email.uk-london-1.oci.oraclecloud.com`; Oracle documents `eu.rp.oracleemaildelivery.com` (checked). High. "Port 25 is always blocked": liftable on request. Medium.
- timezone-patch: `apk add tzdata-backward` is not in the Alpine edge index (checked; older branches not checked). Medium-high. The spec plucks from an empty test database and checks Ruby's zone data, not Postgres's. High. The error comes from the Postgres server, so the fix belongs in the database image; unstated. Medium.
- redis-cleanup: `--scan MATCH 'stat:*'` is not the syntax (`--pattern`); I believe redis-cli ignores the extra args and scans every key, so the loop would UNLINK the whole DB. Medium-high, inferred. `config.options[:dead_timeout]`: the key is `dead_timeout_in_seconds`. High. "`stat:*` keys never expire": they are small counters with a TTL. High. "Eviction by the kubelet": it is a cgroup OOM kill. Medium-high. `CONFIG SET` is lost on pod restart. High.
- type-or-id-mysql: with equality on both columns, column order barely affects the seek. High. "MySQL never has to look at the Table Data" for a `SELECT *`. High. "MySQL's prefix compression": not InnoDB. Medium.
- cache-check: "`Current (A)` value fluctuates wildly": it is the negotiated rating, not live current. Medium. A 30W charger grades any cable "LOW". High.
- faster-rails-docker: lock dirs are in `/tmp`, which is per container, so installs are not serialized across services. High. Dockerfile uses `/opt/wfb`, compose mounts `/opt/app`. Medium.
- optimize-1c1g: `vm.vfs_cache_pressure=200` described as reducing cache pressure; it raises it. Medium.
- llm-strengths: `return exec(code)` returns None and runs unsandboxed. High. Five-number addition "may get it wrong": stale. Medium.
- generalization: the cats and mice puzzle as a failure case is untested and likely stale. Medium.
- my-hero: Prince Asaka "签署" the kill order is disputed by historians. Medium, inferred.

### Overlap clusters

- who-I-am, second-me, second-me2: one thesis three times, same kitchen scene.
- what-is-llm, generalization, llm-strengths: "pattern matching, cannot compute, validate".
- ai-application-architecture, context-engineering, logic-driven: same layers, same `build_context` idea.
- optimize-1c1g, blog-websiste-techstack: the second is an appendix to the first.

### Best 3 / worst 5

Best:
- faster-rails-docker-feedback-loop: real apps, real entrypoint, names its trade-offs.
- vite-pnpm-migration: the recursion loop and corepack failures read as lived.
- smtp-oci: followable end to end once the SPF line is fixed.

Worst:
- redis-cleanup: could delete a keyspace or evict Sidekiq jobs.
- stacked-git-worklflow: the headline commands fail.
- type-or-id-mysql: confident verdict on a wrong model of B-tree lookups.
- ai-impact-sdlc: nothing beyond what the title predicts.
- who-I-am and second-me (tie): chat output, duplicated.

Side note, inferred: `Planning::Private::Models::FormationPositionView`, `Course#linked_course_uuids_and_self*` and the app names `wfb`, `n2r`, `turtle` look like internal identifiers; confirm they are fine to publish.
