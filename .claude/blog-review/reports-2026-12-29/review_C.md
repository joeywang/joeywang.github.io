# Cohort C review (51 posts, all read in full)

No code was executed; technical findings are from reading, with confidence stated. No post earned an A.

### Per-post table

| file | grade | main weakness |
|---|---|---|
| 2025-04-01-bst-test.md | C | DST examples do not behave as their comments claim |
| 2025-04-04-redis-avoid-racing.md | C | Spec contradicts the lock code; never argues lock vs plain rescue |
| 2025-04-22-nokogiri-load-problem.md | B | Real debugging; fixes section speculative |
| 2025-04-25-js-error.md | C | Generic tutorial, skips real gaps (cross-origin, source maps) |
| 2025-04-26-catch-exceptions-catch.md | C | Best-practice list in C#/Java, no case |
| 2025-04-26-db-deadlock-foreign-key.md | D | Pasted chat answer addressed to "you"; no intro, no deadlock shown |
| 2025-05-01-io-cpu-bound.md | C | Synthetic Python toy, no real endpoint |
| 2025-05-03-db-design-jsonb-columns.md | B | SQL does not run; otherwise a clear judgment |
| 2025-05-04-gvl-parallel.md | C | Pinned, yet no benchmark output and a removed API |
| 2025-05-06-web-worker-vs-service-worker.md | C | MDN-level comparison |
| 2025-05-07-warden-session-cookie.md | C | Step list switches flows midway; no ending |
| 2025-05-08-rails-headers.md | C | Strawman question; ignores `Authorization` |
| 2025-05-11-registration-wizard.md | C | Stores password in session, calls it secure |
| 2025-05-12-button-to-rails-7.md | C | Core premise about Rails 6 output is wrong |
| 2025-05-17-gcloud-bucket-compression.md | C | Docs walkthrough; sample output not real |
| 2025-05-24-mock-vs-realm-test.md | C | Tool tour; CI snippet runs nothing |
| 2025-05-29-docker-sync.md | D | Obsolete advice, invented benchmark table |
| 2025-06-01-gcp-502-two-systems.md | C | Diagnosis hedged, likely wrong for NEG clusters; diagram missing |
| 2025-06-02-db-design-optional-attributes.md | C | Rejects nullable column because it "feels untidy" |
| 2025-06-02-pgpool-performance.md | C | Checklist with no case, stops mid-air |
| 2025-06-02-user-impersonation.md | C | README rewrite; auth guard commented out |
| 2025-06-17-image-sizes.md | C | 2,000 words against a dead jQuery plugin |
| 2025-06-18-variants-storage.md | C | Chat residue; stale Active Storage API |
| 2025-07-01-local-https.md | C | Four-tool tour; two configs broken |
| 2025-07-13-js-engine-react-native.md | C | Per-build toggle does nothing; unsourced figures |
| 2025-07-14-closure-block-languages.md | C | Textbook tour; promised generator missing for Ruby |
| 2025-08-09-migrate-gcp-load-balancer.md | B | Docs restated, no observations; `layout: page` |
| 2025-08-10-postgres18.md | D | Feature list vague and wrong; no commands |
| 2025-08-11-android-build-in-github-actions.md | C | Timings unmeasured; duplicates next post |
| 2025-08-11-build-react-native-android-github-actions.markdown | C | Omits the Gradle signing config it depends on |
| 2025-08-19-vscode-ruby-debugging.markdown | D | Conflates Liquid LSP with Ruby; launch configs are not rdbg |
| 2025-09-13-aws-vault-security.md | B | Never mentions SSO, the no-long-lived-key option |
| 2025-09-14-binding-localhost.md | C | Tables only; starts at "Step 2"; no ending |
| 2025-09-15-factorybot-fixture.md | C | One-sided; ignores factory drift from real states |
| 2025-09-16-data-cleanup-between-tests.md | C | Root cause asserted, not shown; theatrical voice |
| 2025-09-17-nginx-499-timeout.md | C | Snippet outline; timeout advice does not address 499 |
| 2025-09-18-shared-db-to-api.md | C | Generic architecture essay, no system behind it |
| 2025-10-01-css-style-to-web-app.md | C | Beginner content; ignores Sass |
| 2025-11-01-wsl-ssh-access.md | B | Solid how-to; fragile reboot script |
| 2025-11-02-connection_pool_3.md | B | Blames Ruby 3.4; picks riskiest fix unargued |
| 2025-11-05-md5-obsolete-pg.md | B | Skips client-driver SCRAM prerequisite |
| 2025-11-06-error-tracking.md | C | Stale analytics.js; no consent caveat |
| 2025-11-09-improving-performance-with-load_async-in-rails8.markdown | D | The API described does not exist |
| 2025-11-10-postgresql-setup-on-ubuntu.md | B | Useful; stray unrelated section 9 |
| 2025-11-12-dns-leak.md | C | Chat residue; overstated Private Relay claims |
| 2025-12-03-ssh-socks5-proxy.md | C | Boilerplate-heavy; advises dodging employer DNS |
| 2025-12-04-rtsp-live-streaming.md | B | Good; camera model never named |
| 2025-12-20-transactions-touches-async.md | B | Real trade-offs; anti-pattern rationale backwards |
| 2025-12-21-rails-styles.md | D | Duplicate of previous post as a "mandatory" company guide |
| 2025-12-29-kube-node-upgrade.md | C | Claims production basis, shows no command |
| 2025-12-30-western-world.md | C | Philosopher name-drops, no argument of its own |

### Recurring patterns

1. **Code that was never run (~20 posts).** Snippets contradict the prose or cannot work. `expect(controller.results).to eq([:locked, :skipped])` (redis-avoid-racing: the first call releases the lock in `ensure`).
2. **Chat-answer residue (5).** Text addressed to an unseen asker. "Your assumption is generally correct" (db-deadlock-foreign-key); "As you discovered" (dns-leak); "The Scenario You Encountered" (variants-storage).
3. **Docs tour with no case (~30).** No versions, no output, no observed failure. "Before troubleshooting, it helps to know the usual culprits" (pgpool-performance).
4. **Unverifiable numbers and staged output (~6).** "Bind mount w/ node_modules | 10-20+ | Very slow" (docker-sync); curl output dated 27 Jun 2025 in a 17 May post (gcloud-bucket-compression).
5. **Promise exceeds delivery (~8).** "based on patterns actually run in production rather than idealized diagrams" (kube-node-upgrade, zero commands).
6. **Pros/Cons bold-bullet scaffolding and restating endings (~20).** "**Simplicity:** Rails' session API is straightforward." (registration-wizard).
7. **Stale at publication (~8).** "Tool: `docker-sync` (macOS only)" (docker-sync); also analytics.js, Foundation Interchange, Flipper.
8. **Security and trust blind spots (~5).** Password in session, impersonation guard commented out, proxying around ad blockers, bypassing corporate DNS. "#   redirect_to root_path, alert: ..." (user-impersonation).

### Suspected technical errors or stale claims

- load_async: `users.load_async(:posts)`. No such API; `load_async` is an argument-less Relation method from Rails 7.0; setting is `global_executor_concurrency`. High.
- postgres18: "pg_upgrade does not transfer optimizer statistics". PG18 does; parallel apply is PG16; real PG18 features absent. High.
- button-to: "In Rails 6, this `button_to` rendered a simple `<input type="submit">`". It always wrapped a form; the change was input to button. High.
- bst-test: "# => ... 01:30:00 GMT (silently rolled back)". ActiveSupport moves forward to 03:30 BST and raises nothing; `zone.local(..., true)` is not a DST flag; the "fails in CI" spec passes in any zone. Medium-high.
- vscode-ruby-debugging: `"type": "ruby"` with `DEBUGGER_STORED_RUBYLIB` is the legacy extension, not rdbg. High.
- local-https: `listen 80; return 301` inside the 443 server loops; `cert-manager-webhook-ca` is not the issuer CA. High.
- docker-sync: "Use `.dockerignore` to skip syncing". It affects build context only. High.
- nginx-499: `(1..50_000_000).sum` is O(1) in Ruby; `worker_timeout` is not a request timeout. High / medium-high.
- mock-vs-realm-test: `--tag ~vcr` on a spec whose only example is vcr-tagged. High.
- user-impersonation: "`session[:true_user_id]`"; pretender stores the impersonated id, and guards must use `true_user`. Medium-high.
- data-cleanup: JS specs "always break this rule". Rails 5.1+ shares the connection; in-process Rake tasks do too. High.
- md5-obsolete-pg: "No forced app changes". Old drivers break at password rotation, not at the hba flip; PgBouncer needs more than `auth_type`. Medium-high.
- js-engine-react-native: `resValue "boolean", "enableHermes"` does not select the engine; Flipper Podfile is stale. Medium-high.
- gvl-parallel: `ractors.each(&:take)`; `Ractor#take` was removed in Ruby 4.0. Medium-high.
- db-design-jsonb-columns: `ON lesson.lesson_id` with table `lessons`. High.
- gcp-502: "It might just check if a TCP connection can be made". Default is HTTP GET /; NEG readiness gates and termination 502s are ignored. Medium.
- connection_pool_3: "Ruby 3.4 keeps that tightening". The break is connection_pool 3 on any Ruby 3. Medium-high.
- western-world: "习得性无助" misapplied; the Sublime upload is the season 2 finale, not the series end. Medium.

### Overlap clusters

- transactions-touches-async and rails-styles (same content twice).
- android-build-in-github-actions and build-react-native-android-github-actions (same day, contradictory secrets advice).
- db-design-jsonb-columns and db-design-optional-attributes.
- dns-leak and ssh-socks5-proxy.
- js-error, catch-exceptions-catch, error-tracking.
- mock-vs-realm-test, factorybot-fixture, data-cleanup-between-tests, and the spec section of warden-session-cookie.
- io-cpu-bound, gvl-parallel, nginx-499-timeout.
- md5-obsolete-pg, postgresql-setup-on-ubuntu, pgpool-performance (auth).
- image-sizes and variants-storage (same course-logo task; inferred).

### Best 3 / worst 5

Best:
- connection_pool_3: real stack trace, root cause, patch, verification, removal plan.
- nokogiri-load-problem: actual `LD_DEBUG` evidence and a causal chain.
- rtsp-live-streaming: stepwise elimination with real error strings.

Worst:
- improving-performance-with-load_async-in-rails8: built on an API that does not exist.
- postgres18: wrong features, published before release, no commands.
- db-deadlock-foreign-key: unedited chat reply.
- vscode-ruby-debugging: wrong tools and configs under a confused title.
- docker-sync: obsolete, with an invented benchmark table. (rails-styles is a close sixth: unpublish or merge.)
