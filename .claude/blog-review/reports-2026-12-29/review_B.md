# Cohort B review (64 posts, 2024-09-01 to 2025-03-30)

All 64 posts read in full. Technical flags are from reading, not from running the code; confidence is stated. Length runs over ~900 words because the 64-row table alone uses most of that budget.

### Per-post table

| file | grade | main weakness |
|---|---|---|
| 2024-09-01-demystifying-number-overflow… | C | Docs-level; wrong Ruby version claim; unexplained snippets |
| 2024-09-02-how-to-debug-react-applications | C | Install-instructions tour, no bug debugged |
| 2024-09-03-google-cloud-container-credential-rotation… | C | Zone passed as `--region`; no observed run, no downtime notes |
| 2024-09-05-rack-the-swiss-army-knife… | C | Snippet dump; empty sections; `config.ru` never calls `run` |
| 2024-09-06-deep-dive-into-rufus-scheduler… | B | "Polling is a bottleneck" asserted, never measured |
| 2024-09-07-…rufus-scheduler-vs-sidekiq-scheduler | D | Premise wrong: sidekiq-scheduler runs on rufus-scheduler |
| 2024-09-15-adb-shell-pm | B | Minor: full uninstall of system apps needs root |
| 2024-09-18-building-your-own-speech-to-text… | B | Trade-offs have no numbers (latency, memory) |
| 2024-09-24-k3s-setups | C | Pins EOL v1.23.3; cert check inspects the wrong cert |
| 2024-09-28-a-tale-of-tabs-and-tokens | C | Good diagnosis; token in localStorage with no XSS trade-off |
| 2024-10-05-…react-from-16-to-17 | B | Real fixes, misattributed cause (`spyOn` claim wrong) |
| 2024-10-05-…react-from-17-to-18 | C | Thin; "act() changed slightly"; no failures shown |
| 2024-10-08-…openvpn…specific-ips-only | D | iptables rules as written do not enforce the restriction |
| 2024-10-10-passing-sass-variables… | C | Parsed env var never wired in; variable names inconsistent |
| 2024-10-17-dive-into-kaminari-anonymous-modules | C | "Kaminari source" looks invented; debug helper would raise |
| 2024-10-19-multiple-command-in-container | C | Premise shaky; entrypoint script never reaches `wait` |
| 2024-10-20-leapp-vs-aws-vault | C | Feature comparison without use; Leapp CLI commands doubtful |
| 2024-10-20-list-of-tools | D | One bare URL; unpublish |
| 2024-10-20-migrate-kaminari-to-will-paginate | C | Never says why migrate; jQuery padding |
| 2024-10-21-how-to-debug-docker-image-builds | B | Best Docker post, but `--on-error=continue` is not a real invocation |
| 2024-10-22-…buildx-debugging-guide-using-on-error | D | Whole post rests on wrong flag; output looks fabricated |
| 2024-10-24-…three-way-merge-with-neovim… | C | Config and commands don't match each other |
| 2024-10-25-docker-secrets-management… | C | Hand-made `docker history` output; weak verification command |
| 2024-10-26-…kubernetes-shell-aliases… | B | Text says "label", code greps names |
| 2024-10-27-…ruby-internals…object-ids | D | Central `object_id` claim false since Ruby 2.7 |
| 2024-11-01-jq-and-yq | B | Closing "notes from real data" is generic |
| 2024-11-06-…retry-mechanisms | D | Nonexistent Docker flags; retry loop passes on total failure |
| 2024-11-12-…android-development-build-and-debug-tips | C | Command cheat sheet, no problem solved |
| 2024-11-26-…linux-kill-signals… | D | preStop, supervisord, and trap/exec explanations all wrong |
| 2024-12-06-crafting-elegant-ruby… | C | "Nine walks" miscounted; no benchmark; ignores `group_by` |
| 2024-12-07-docker-secrets-demystified | C | "Safe" clone example leaves token in `.git/config` |
| 2024-12-30-kaniko-ci | D | GitHub Actions and CircleCI examples cannot run; Kaniko since archived |
| 2025-01-01-otp-migration | B | ASCII "workflow" section is filler |
| 2025-01-02-…second-page-from-multiple-pdfs… | C | Trivial note; generic troubleshooting |
| 2025-01-03-font-support-with-prawn-and-test | D | Vacuous bullet lists; never states the actual cause |
| 2025-01-04-rails-racing-jobs-sidekiq-sqs | B | Strong story; fix snippet lacks `id` scope; Laravel claim wrong |
| 2025-01-04-redis-upgrade-with-helm | D | Fabricated `helm history` output; "without downtime" unsupported |
| 2025-01-05-save-saveorfail | D | Core claim wrong: `save()` throws on constraint errors |
| 2025-01-06-n-plus-1-pitfalls | B | Clear; the `joins` "fix" reintroduces N+1 |
| 2025-01-06-test-best-practice | C | Textbook pyramid, toy examples in four languages |
| 2025-01-07-handle-includes-with-alias | D | Arel/aliasing reasoning appears confabulated |
| 2025-01-08-lambda-when-touse | C | Pros/cons listicle, no numbers |
| 2025-01-09-node-upgrade-with-db | D | Feature catalogue; "real-world example" is a noun list |
| 2025-01-10-parameters-code-smell | C | Textbook; two of five refactors make the code worse |
| 2025-01-11-api-design-slot-replacement | C | Skips the hard part (double booking) |
| 2025-01-12-retry-with-exception | C | Exception cost irrelevant next to `sleep 1`; backoff swallows error |
| 2025-01-13-debug-instructions | D | Comparison table wrong; nonexistent PHP function |
| 2025-02-02-zero-trust-monitor | B | Notifies every run, not on change as claimed |
| 2025-02-03-zero-trust-monitor-disconnect | D | Evading employer security controls; toggle logic flips each run |
| 2025-02-09-nodejs-proxy | B | CRA-only, deprecated the month it was published |
| 2025-02-11-db-config-test | B | Hypothetical, not an incident; cross-service test hand-waved |
| 2025-02-14-deadlock-with-index | D | Invented "gap insertion intent" concept; lock semantics wrong |
| 2025-02-15-uv-poetry | D | Wrong about uv at time of writing |
| 2025-02-16-out-of-order-updates | C | Each "fix" snippet has the race it describes |
| 2025-03-01-npm-ci | B | Real bug, well told; misses Husky's own documented guard |
| 2025-03-02-duplicate-dealing | C | "Safer" version barely differs; recommends non-atomic `find_or_create_by` |
| 2025-03-03-class-override | C | Invalid PHP; ignores uopz's restore functions |
| 2025-03-15-slow-test-debug | B | Root cause inferred ("likely"), log contradicts the text |
| 2025-03-16-conflict-ideas (Chinese) | D | 17 KB of "it depends"; lighthouse opening, empty 结论 |
| 2025-03-16-quay.io-github-actions | C | Image path uses robot username, so push target is wrong |
| 2025-03-17-make-bash-work | B | Garbled glob in an `rm` example |
| 2025-03-19-debug-xiaomi-sim | C | Generic checklist, no actual case |
| 2025-03-28-redis-split-brain | C | Misdescribes split-brain; omits `min-replicas-to-write` |
| 2025-03-30-code-review-anti-patterns | B | Readable but nothing from experience |

No A grades: nothing here I would link to a peer without edits.

### Recurring patterns

1. **Code that was never run** (~25 posts). Commands, flags and snippets that fail or do the opposite of the prose. This is the biggest trust risk: an expert reader stops at the first one. `docker build --network-retry-count 3` (2024-11-06 retry).
2. **Confident internals explanations that are wrong** (~12). Fluent mechanism stories with no source or experiment behind them. "For a regular, heap-allocated object, `object_id * 2` approximates the hex address" (2024-10-27).
3. **Invented or unverifiable evidence** (~8). Sample output, "library source" and anecdotes that don't check out. `1  Thu Mar 10 11:13:22 2024  superseded  redis-16.8.5` (2025-01-04 redis-helm): 10 March 2024 was a Sunday, and the other two rows have wrong weekdays too.
4. **Docs tour, no problem** (~22). Feature lists, pros/cons, comparison tables, with no "what happened to me" and no "when not to". "**Communication Plan**: Notify stakeholders about the maintenance window" (2025-01-09).
5. **The bug is named, the fix has the same bug** (~8, mostly concurrency and security). "Auth token in `localStorage`… models that correctly" (2024-09-28), two bullets after faulting cookies for being script-readable.
6. **Stamped-on endings and uniform voice** (~22 use a "The principle / The pattern / The takeaway" heading). Closers follow one template of negated contrast plus aphorism: "The tooling changes between frameworks; the concurrency problem does not." (2025-01-04 racing-jobs). "Actually" appears 53 times across the cohort.
7. **Leftover generation and conversion artifacts** (11 posts end with a literal `</content>` line; several keep `---` rules, `1\.` escaped headings, or a duplicated in-body title). `</content>` (2025-01-06-n-plus-1-pitfalls).
8. **Stale at or soon after publication** (~10). EOL versions and deprecated tools presented as current. `INSTALL_K3S_VERSION="v1.23.3+k3s1"` (2024-09-24).

### Suspected technical errors or stale claims

Table rows already name the smaller ones (09-01, 09-28, 10-10, 01-03, 01-13, 03-02, 03-16-quay, 03-17); the ones below matter most.

- **09-07 rufus-vs-sidekiq**: "Job Check Method: Efficient Redis-based polling". sidekiq-scheduler uses rufus-scheduler in-process to enqueue. High.
- **10-27 ruby-internals**: "`object_id * 2` approximates the hex address". False since Ruby 2.7; their own `8980` vs `0x12029fb50` disproves it. High.
- **01-05 save-saveorfail**: "`save()` … does not throw on failure". Eloquent `save()` throws `QueryException` on constraint errors. High.
- **02-15 uv-poetry**: "`uv pip install -r poetry.lock`"; "No publishing features yet". Both wrong by February 2025. High.
- **11-26 kill-signals**: preStop `sleep 30` presented as extending the grace period (it consumes it); `trap` before `exec supervisord` is discarded. High.
- **10-22 buildx, 10-21 docker-builds**: `docker buildx build --on-error=continue`. Not a `build` flag; the feature is experimental `buildx debug --on-error=bash build`. High.
- **11-06 retry**: `--network-retry-count` does not exist; `apt-get` on `node:16-alpine`; the `for` loop exits 0 after five failures. High.
- **10-08 openvpn**: `client-connect` appends ACCEPT rules after the previous connect's DROP; in the manual version the subnet-wide ACCEPT precedes the per-client DROP. High.
- **12-30 kaniko**: `/kaniko/executor` on `ubuntu-latest`; shell commands in the shell-less executor image. High. Kaniko was archived in 2025.
- **02-14 deadlock**: "gap insertion intent" is not a database concept; "Exclusive (X) Lock: Blocks all other reads" is wrong under MVCC. High. The quote attributed to "a common microservices design principle" is unsourced.
- **01-07 includes-alias**: "`User.arel_table[…]` resolves to whatever Rails actually names the table". It always emits `users`. Medium-high.
- **03-28 redis-split-brain**: "aggressive default (around 5000ms)". Sentinel's default is 30000. High. "Each faction elects its own master" is not how quorum failover works. Medium-high.
- **01-04 racing-jobs**: `User.where('version < ?', …).update(…)` has no `id` scope. High. "Neither uniqueness nor throttling is built in" ignores Laravel's `ShouldBeUnique` and `RateLimited`. High. The two Laravel packages named may not exist. Unsure.
- **01-06 n-plus-1**: `joins(:courses).where(...)` then `program.courses.each` is N+1 again and returns inactive courses. High.
- **12-07 docker-secrets-demystified**: `git clone https://token:$(cat …)@github.com/…` leaves the token in `.git/config` in the layer. High.
- **10-17 kaminari**: the quoted `Kaminari::PageScopeMethods` code is not Kaminari's. Medium-high.

### Overlap clusters

- Out-of-order job updates: 2025-01-04-rails-racing-jobs, 2025-02-16-out-of-order-updates (and partly 2025-03-02-duplicate-dealing). Merge into one.
- Kaminari anonymous module: 2024-10-17, 2024-10-27 (same bug), with 2024-10-20-migrate-kaminari as the unstated sequel.
- Docker secrets: 2024-10-25, 2024-12-07.
- Docker build debugging: 2024-10-21, 2024-10-22.
- Rufus: 2024-09-06, 2024-09-07 (paragraphs repeated).
- Cloudflare WARP: 2025-02-02, 2025-02-03.
- Kubernetes drain, PDB, graceful shutdown, Redis: 2024-11-26, 2025-01-04-redis-upgrade, 2025-01-09, 2025-03-28.
- `includes`: 2025-01-06-n-plus-1, 2025-01-07.
- React upgrades: the two 2024-10-05 posts.
- Retries: 2024-11-06, 2025-01-12.

### Best 3 / worst 5

Best:
- 2025-03-01-npm-ci: a real failure, the dead ends tried, and a fix you can paste.
- 2025-03-15-slow-test-debug: the only post that sounds like one person debugging; needs the root cause proven.
- 2025-01-04-rails-racing-jobs-sidekiq-sqs: right judgment (version check beats locks); fix the snippet and the Laravel claims.

Worst:
- 2025-02-14-deadlock-with-index: an invented concept at the centre of a database post.
- 2025-01-05-save-saveorfail: the one distinction the post exists to explain is wrong.
- 2025-02-15-uv-poetry: wrong about the tool on the day it was published.
- 2024-10-22-…buildx…on-error: a non-working flag with made-up terminal output.
- 2024-10-20-list-of-tools: a URL, not a post. Also consider unpublishing 2025-02-03-zero-trust-monitor-disconnect: blocking an employer's security tooling reads badly to a consulting client.
