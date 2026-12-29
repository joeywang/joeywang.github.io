# Cohort A review (55 posts, all read in full)

Checked by running locally: Ruby 3.4 / Python / Node float and rounding outputs. Everything else under "errors" is from reading, with confidence stated.

### Per-post table

| filename | grade | main weakness |
|---|---|---|
| 2006-01-02-register-function.md | D | Context-free internal spec fragment; no reader |
| 2006-01-03-unicon-chinese-support.md | C | Outline-level steps, not reproducible; historical curiosity only |
| 2006-01-04-netscreen-5gt-password-recovery.md | C | Usable note; steps 4/5 duplicate; moralizing 结语 |
| 2006-01-05-linux-routing.md | D | Man-page paraphrase with transcription errors |
| 2006-01-06-kitty-rebellion.md | C | Pet essay polished into stock prose, stock moral ending |
| 2006-01-07-dns-nslookup-guide.md | D | Record-type list from docs; typo'd command; prose/command mismatch |
| 2006-01-08-php-beginner-problems.md | D | 14 one-line tips, several say nothing ("表现不同" without saying how) |
| 2006-01-09-rsync-backup-guide.md | D | Table of contents of a missing article; zero commands |
| 2006-01-10-rsync-file-sync.md | D | One-sentence stub sections; duplicates previous |
| 2006-01-11-cross-cultural-life.md | C | Diary with a heading per paragraph; title oversells |
| 2007-01-01-big5-encoding.md | D | Code is broken; title promises 转换, none shown |
| 2014-01-01-count-size-for-lessons.md | D | Bare snippet, magic `-501`, no prose |
| 2018-01-01-compress-images-with-ffmpeg.md | D | Bare one-liners; first is a video; JPG→PNG is not compression |
| 2020-03-04-defending-against-dos-attacks-a-comprehensive-guide.md | D | Generic listicle with wrong/irrelevant examples |
| 2021-01-01-database-auditing-article.md | D | Pros/cons listicle, no judgment, Java/SQL Server padding |
| 2023-03-04-power-of-unscope.md | D | Invented APIs; much of the code cannot run |
| 2024-01-04-rake-test-console-and-server-understanding-the-differences.md | B | Omits eager loading, the real console/rake/server difference |
| 2024-02-04-soft-delete-solutions-discard-or-actasparanoid.md | B | One factual error on Discard cascade; otherwise real judgment |
| 2024-02-05-share-db-structure.md | B | Sound but hypothetical (App A/App B), no lived case |
| 2024-03-24-oom-and-background-jobs-a-troubleshooting-adventure.md | C | Incident with no evidence shown; Kubernetes OOM mechanics wrong |
| 2024-04-01-pgpool-for-postgres.md | C | Broken YAML/probe; example doesn't illustrate the setting |
| 2024-04-02-gcp-502-error.md | C | Root cause never established; ends "subsequent article" |
| 2024-05-01-rds-with-k8s-postgre.md | C | Migration plan never moves the data; PITR claim doubtful |
| 2024-05-03-redis-for-rails.md | C | Bullet fragments; promised "real outages" never appear |
| 2024-05-05-pgpooII-to-postgres.md | C | Résumé warm-up; no error text, no actual values |
| 2024-05-06-dynamic-update-for-performance.md | C | Code contradicts prose; "1000 rows" is not a scale problem |
| 2024-05-08-devise-metaprogramming-debugging.md | C | Premise wrong (not `define_method`); several snippets cannot run |
| 2024-05-19-the-configuration-chronicles.md | C | Five-language tour (incl. Windows Registry); good last section buried |
| 2024-05-21-rails-config-secrets.md | D | Tells readers not to commit `credentials.yml.enc`; templated sections |
| 2024-06-01-session-stores.md | D | Wrong claim on encryption key; two stores get two sentences each |
| 2024-06-09-irbrc-for-development.md | C | 370-line dump; some helpers broken; intro claims false |
| 2024-07-01-sidekiq-with-redis.markdown | B | Best narrative, but recommends eviction on a Sidekiq Redis |
| 2024-07-02-advanced-debugging.markdown | B | Good escalation frame; rbtrace and Service examples shaky |
| 2024-07-03-n-plus-one.markdown | A | No ending, no Rails version |
| 2024-07-04-check-sidekiq-jobs.markdown | B | Snippet; no Sidekiq version (API changed in 7.x) |
| 2024-07-10-redis-sentinel-mode.md | C | Clear but zero config or client code; no failure modes |
| 2024-07-21-the-curious-case-of-0-1-0-33-0-43.md | B | Standard material; two printed outputs wrong |
| 2024-07-22-script-to-logical-upgrade-postgresql.md | C | Script has bugs, no cutover; "zero-downtime" unearned |
| 2024-07-28-delete-all-and-destroy-all.md | B | Opening incident dropped; misses association `delete_all` |
| 2024-08-01-serialization.markdown | D | No measurements; `load_async` example invalid |
| 2024-08-02-fail-vs-raise.markdown | A | Small; none worth fixing beyond a nit |
| 2024-08-03-gvl-ractor.markdown | B | Real benchmark, but workloads are not equal |
| 2024-08-08-slack-notify.markdown | C | Uncredited-looking sample dump (inferred); send not awaited |
| 2024-08-10-upgrade-rails-to-7.2.md | B | Real and useful, but no "why" and 3 of 4 lack the error |
| 2024-08-13-whisper-speech-to-text.md | D | Three links; pinned |
| 2024-08-15-resolving-sequence-conflicts-after-upgrading-postgresql.md | C | Function sets sequence to MAX-1; cause hand-waved |
| 2024-08-18-mastering-github-action-variables-for-powerful-workflows.md | C | Docs tour; omits `vars`, `GITHUB_ENV`, injection risk |
| 2024-08-19-materialized-view.md | C | No SQL; omits `CONCURRENTLY` and locking; pgpool bolt-on |
| 2024-08-20-rails-in-k8s.md | D | No manifest, no command; generic; pinned |
| 2024-08-22-round-is-not-always-what-you-expect.md | D | Body and conclusion contradict; explanations wrong |
| 2024-08-23-common-commands-for-mysql.md | D | Cheat sheet |
| 2024-08-24-mastering-process-management-with-supervisord.md | C | Docs tour; defers to official docs at the end |
| 2024-08-27-understanding-scorm-the-digital-learning-standard.md | C | Definition tour; filler "parts" list; no code |
| 2024-08-28-building-and-deploying-pgpool-images-with-github-actions.md | C | Line-by-line YAML narration; Dockerfile absent |
| 2024-08-31-container-security-with-fine-grained-permission-control.md | C | Real terminal output, but manifest invalid and octal mislabeled |

### Recurring patterns

1. **Code that was never run** (~15 posts). Invented APIs, invalid manifests, scripts with dead branches. This is the trust-killer for a peer reader. `ClassRoom.find(1).load_async.students.load_async.lessons` (serialization); `with :recent, :published` (unscope).
2. **Incident posts without the incident** (~8). The opener promises a real failure; the body is generic advice with no log line, value, or timeline. "After adjusting these settings, we resolved the connection issues." (pgpooII-to-postgres)
3. **Docs tour / pros-cons listicle** (~18). Definitions a reader gets from the manual, no "when not to". "**Pros:** - Low performance overhead … **Cons:** - Requires PostgreSQL knowledge to set up" (database-auditing)
4. **Grafted editorial voice** (~20, inferred to be a later rewrite pass). A punchy opener and an aphoristic closer wrapped around an untouched generic middle, so voice changes mid-post. 11 posts end on an identical `## The principle` heading; 17 lean on "actually" ("What actually matters", "The part that actually matters", "What actually fixed it"). Compare gcp-502's middle: "Upon reviewing the logs, it was discovered that…"
5. **Title/description promises more than the body** (~10). "Zero-Downtime PostgreSQL Upgrades" has no cutover; "conflating the two causes real outages" (redis-for-rails) shows none; big5 promises 转换.
6. **Stubs, dumps, and outlines published as posts** (~13). "提供多个实用脚本，包括增量备份、备份至空闲硬盘、CVS树镜像等。" with no scripts (rsync-backup-guide). Four of these weak posts are pinned (whisper, rails-in-k8s, serialization, kubegres).
7. **No versions, prerequisites, or verification step** (~25). Sidekiq API snippets, Ractor code, Kubegres, 7.2 upgrade fixes: none say what version or how to confirm it worked.
8. **Placeholder dates** (inferred): 2006-01-02 through 01-11 consecutive days, several `-01-01`; cross-cultural-life is dated January but says "2006年2月27日".

### Suspected technical errors or stale claims

- **rails-config-secrets**: "Never commit `credentials.yml.enc` or `master.key`". The encrypted file is meant to be committed. High. JRuby/Spring Cloud Config snippet looks invented. Medium.
- **session-stores**: "The encryption key changes with each response". The key derives from `secret_key_base`; it does not rotate per response. High. Redis "server solution" sits under the cookie-store heading; `rds://` scheme.
- **power-of-unscope**: "`unscoped`: This is an alias for `all`"; `with` "define a new scope"; `only` "specify only certain columns"; `Post.where(:published)`; `unscope(order: :published_at)` (hash form accepts only `:where`). All wrong. High.
- **serialization**: `find(1).load_async` is invalid (`find` returns a record); "combined with `Concurrent::Async`" is not a thing. High.
- **devise**: "defines the real method at runtime with `define_method`". Devise uses `class_eval` on a heredoc string. High. `debugger.break MyController, :current_user` and `rails server --debugger` are not current APIs. Medium-high. The "inside the method itself" snippet is not runnable.
- **irbrc**: `set_breakpoint` redefines the method then calls `super`, so the original is lost. High. `list_constants` defined twice. Intro says "fifty methods" (32 `def`s) and "everything… is lazy" while `net/http` is required and patched eagerly.
- **sequence-conflicts**: `setval(seq, MAX(col) - 1)` makes the next `nextval` return MAX: a guaranteed duplicate key. High. The bash variant is correct. Cause is hand-waved; inferred real cause is that logical replication (the author's own upgrade script) does not copy sequence values.
- **logical-upgrade script**: existence check queries `pg_publication where name=…` on the target (should be `pg_subscription`/`subname`; column `name` does not exist), which aborts under `set -e`. High. Prose says the password handling "strips single quotes"; the code doubles the first one only. High. Functions are never called. No mention of sequences, DDL, replica identity, `wal_level`, or cutover.
- **round**: C# "Default rounding, results in 2.7" is wrong, and the takeaway then says C# gives 2.68. Intro says "three different answers", takeaway shows two. Ruby "rounds to the nearest even number" is wrong (and prints 2.68, verified). Python's 2.67 is attributed to half-to-even; the real reason is that 2.675 is stored as 2.67499…. High.
- **floating-point**: `0.1 + 0.33` is `0.43000000000000005`, not `…004`; `puts BigDecimal` prints `0.43e0`. Verified.
- **container-security**: "110 110 0 = 432" labeled octal; octal is 660, and 432 is its decimal value (the actually useful point about `defaultMode`, never stated). High. `fsGroup`/`supplementalGroups` are pod-level, not container-level. High. Output shows no group 4000 despite the config. Closing "as its own file owner" contradicts "non-owners of the program files".
- **pgpool-for-postgres**: CPU request (1) exceeds limit (0.5), rejected by the API. High. `PG_PASSWORD` should be `PGPASSWORD`; `-c SELECT 1` is unquoted. High. `average(price)` should be `avg`. The in-transaction example is already covered by the default setting, so it does not show why `always` is needed. Medium.
- **oom**: "the kubelet… asks the host kernel's OOM killer to act". The cgroup limit is enforced by the kernel directly; and `kubectl describe pod` does show `OOMKilled`/exit 137, which the post says is indistinguishable. Medium-high. The `oom_score` factor list (PSS, kernel thread count) looks invented. Medium.
- **sidekiq-with-redis**: `maxmemory-policy volatile-lru` on the Redis that backs Sidekiq; Sidekiq requires `noeviction` or jobs can vanish. High. 117k keys nearly all with TTLs are not queued jobs (a queue is one list key); the inference is shaky. Medium.
- **redis-for-rails**: "Fall back to Sidekiq's inline mode if Redis becomes unresponsive". Inline is a test mode. Medium-high.
- **soft-delete**: Discard "respects `dependent: :destroy`, so associated records get discarded too". Discard does not cascade discards. High.
- **gvl-ractor**: first two snippets compare one task against four; the Ractor `fib` uses a different base case, so 23s vs 15.9s user time is partly a different workload, not "per-message overhead". High. `Ractor#take` is gone in current Ruby. Medium.
- **dos guide**: the iptables rule is a global, not per-IP, limit with no DROP; `sanitize` is XSS, not DoS; blocklist commented "Allow requests". High.
- **pgpooII**: `ALTER SYSTEM` described as "on-the-fly" for `max_connections`/`shared_buffers`; both need a restart. High.
- **kubegres**: "point-in-time recovery built in" (I believe backup is `pg_dumpall` only; medium). Migration steps never replicate or copy data. High.
- **github-actions-variables**: `secrets.GITHUB_TOKEN` "defined in the repository settings" (it is automatic), and it cannot be passed under that name to a reusable workflow. Medium-high.
- **materialized-view**: "Archiving… move older rows to a separate table" is not possible on a matview; no mention of the exclusive lock or `REFRESH … CONCURRENTLY`. High.
- **supervisord**: `startsecs` comment is wrong (it is how long a process must stay up to count as started). Medium-high.
- **rails-in-k8s**: init container for "exactly once" migrations (init containers run per pod). Medium-high.
- **scorm**: image `src="assets/img/…"` is relative and will likely 404 on the post URL. Medium.
- **linux-routing**: `route add kk s/o` (should be `sl0`); flag `V` (should be `U`). **nslookup**: `a.gtld-reservers.net`; "使用`set all`" followed by `-d3`. High.
- **big5**: `is_big5_compatible` calls `ord` on str characters as if they were bytes; cannot work. High.

### Overlap clusters

- Config/secrets: the-configuration-chronicles, rails-config-secrets (merge; keep the "what actually matters" section).
- pgpool: pgpool-for-postgres, pgpooII-to-postgres, building-pgpool-images, plus the pgpool tail of materialized-view and the migration in kubegres. One solid post is hiding here.
- Redis/Sidekiq: redis-for-rails, sidekiq-with-redis, redis-sentinel-mode, check-sidekiq-jobs.
- PostgreSQL upgrade: logical-upgrade script and sequence-conflicts are cause and effect and should be one post.
- Floats: 0.1+0.33 and round.
- Deletion/scopes: delete_all vs destroy_all, soft-delete, unscope.
- Ruby debugging: devise, irbrc, advanced-debugging.
- GitHub Actions: variables and pgpool-images (same matrix example).
- rsync: the two 2006 posts.
- Kubernetes probes: gcp-502 and pgpool-for-postgres.

### Best 3 / worst 5

Best:
- 2024-07-03-n-plus-one.markdown: every claim shown in real query logs; the antipattern section is the non-obvious part.
- 2024-08-02-fail-vs-raise.markdown: one small question, settled with C source and an lldb backtrace.
- 2024-07-01-sidekiq-with-redis.markdown: real numbers, a wrong first guess, an admitted mistake; fix the eviction advice and it is an A.

Worst:
- 2023-03-04-power-of-unscope.md: fabricated ActiveRecord API on a Rails blog.
- 2024-05-21-rails-config-secrets.md: security advice that is wrong on the first item.
- 2024-08-22-round-is-not-always-what-you-expect.md: contradicts itself and misexplains the result it is about.
- 2024-08-01-serialization.markdown: pinned performance post with no numbers and invalid code.
- 2020-03-04-defending-against-dos-attacks-a-comprehensive-guide.md: generic, and the examples would not defend anything.

Unpublish or move to a notes section with little loss: register-function, count-size, ffmpeg, mysql commands, whisper, both rsync posts, php-beginner, linux-routing.
