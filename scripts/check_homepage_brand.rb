#!/usr/bin/env ruby
# frozen_string_literal: true

# Focused regression check for the personal-brand homepage.
html_path = ARGV.fetch(0, "_site/index.html")
abort "missing generated homepage: #{html_path}" unless File.file?(html_path)

html = File.read(html_path)
failures = []

h1_count = html.scan(/<h1(?:\s|>)/i).length
failures << "expected exactly one h1, found #{h1_count}" unless h1_count == 1

hero = html[/<section class="home-intro.*?<\/section>/mi]
if hero.nil?
  failures << "missing home-intro section"
else
  failures << "hero does not identify education teams" unless hero.match?(/education/i)
  failures << "hero does not identify SaaS teams" unless hero.match?(/SaaS/i)
  failures << "hero does not identify Rails or LMS work" unless hero.match?(/Rails|LMS/i)
  failures << "hero has no Consulting call to action" unless hero.match?(%r{href="/consulting/"})
end

start_here = html[/<section[^>]+aria-labelledby="start-here".*?<\/section>/mi]
expected_start_links = %w[
  /posts/rails-lms-reliability-modernization/
  /posts/the-callback-that-duplicated-a-database/
  /posts/golden-rules-for-cheaper-safer-llm-agents/
]
if start_here.nil?
  failures << "missing Start here section"
else
  expected_start_links.each do |href|
    failures << "Start here is missing #{href}" unless start_here.include?(%(href="#{href}"))
  end

  positions = expected_start_links.map { |href| start_here.index(%(href="#{href}")) }
  if positions.none?(&:nil?) && positions != positions.sort
    failures << "Start here articles are not in the intended Rails/LMS, debugging, AI order"
  end
end

latest = html[/<h2[^>]*>Latest notes<\/h2>.*?<div id="post-list".*?<\/div>\s*<!-- #post-list -->/mi]
if latest.nil?
  failures << "missing Latest notes section"
else
  first_post = latest[%r{href="(/posts/[^"]+/)"}, 1]
  expected_first = "/posts/ci-gates-test-caches-code-graphs/"
  failures << "Latest notes starts with #{first_post.inspect}, expected #{expected_first}" unless first_post == expected_first
end

if failures.empty?
  puts "homepage brand checks: PASS"
else
  warn "homepage brand checks: FAIL"
  failures.each { |failure| warn "- #{failure}" }
  exit 1
end
