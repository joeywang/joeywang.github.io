#!/usr/bin/env ruby
# frozen_string_literal: true

# Focused regression check for primary navigation and brand metadata.
require "cgi"

site_dir = ARGV.fetch(0, "_site")
pages = {
  "home" => "index.html",
  "about" => "about/index.html",
  "consulting" => "consulting/index.html",
  "projects" => "projects/index.html",
  "writing" => "blog/index.html",
  "ai" => "ai-agents/index.html"
}
failures = []
metadata = {}

pages.each do |name, relative_path|
  path = File.join(site_dir, relative_path)
  unless File.file?(path)
    failures << "missing generated page: #{relative_path}"
    next
  end

  html = File.read(path)
  title = html[/<title>(.*?)<\/title>/mi, 1]&.strip
  description = html[/<meta name="description" content="(.*?)"/mi, 1]
  canonical = html[/<link rel="canonical" href="(.*?)"/mi, 1]
  h1_count = html.scan(/<h1\b/i).length

  metadata[name] = {
    title: CGI.unescapeHTML(title.to_s),
    description: CGI.unescapeHTML(description.to_s),
    canonical: canonical.to_s,
    html: html
  }

  failures << "#{name}: expected one h1, found #{h1_count}" unless h1_count == 1
  unless canonical&.start_with?("https://joeyw.reallyenglish.com/")
    failures << "#{name}: canonical does not use joeyw.reallyenglish.com"
  end
  failures << "#{name}: missing description" if description.to_s.strip.empty?
end

unless metadata.empty?
  failures << "site title is not Joey Wang" unless metadata.dig("home", :title) == "Joey Wang"

  descriptions = metadata.values.map { |item| item[:description].strip }
  failures << "strategic pages do not have unique descriptions" unless descriptions.uniq.length == descriptions.length

  keyword_expectations = {
    "home" => /Rails|LMS/i,
    "about" => /Joey|engineer/i,
    "consulting" => /consult|audit|modernization/i,
    "projects" => /project|system|engineering/i,
    "writing" => /writing|articles|notes/i,
    "ai" => /AI|agents/i
  }
  keyword_expectations.each do |name, pattern|
    description = metadata.dig(name, :description).to_s
    failures << "#{name}: description is not page-specific" unless description.match?(pattern)
  end
end

home_html = metadata.dig("home", :html).to_s
nav = home_html[/<nav class="flex-column.*?<\/nav>/mi].to_s
nav_labels = nav.scan(/<span>(.*?)<\/span>/mi).flatten.map do |label|
  CGI.unescapeHTML(label.gsub(/<[^>]+>/, "").strip).upcase
end
expected_nav = ["HOME", "CONSULTING", "PROJECTS", "WRITING", "ABOUT"]
failures << "primary navigation is #{nav_labels.inspect}, expected #{expected_nav.inspect}" unless nav_labels == expected_nav

cname_path = File.join(site_dir, "CNAME")
if !File.exist?(cname_path)
  failures << "generated site is missing CNAME"
elsif File.read(cname_path).strip != "joeyw.reallyenglish.com"
  failures << "generated CNAME does not match joeyw.reallyenglish.com"
end

footer = home_html[/<footer\b.*?<\/footer>/mi].to_s
%w[/ai-agents/ /tools/ /categories/ /tags/ /feed.xml].each do |href|
  failures << "secondary navigation is missing #{href}" unless footer.include?(%(href="#{href}"))
end

if failures.empty?
  puts "brand metadata checks: PASS"
  exit 0
end

warn "brand metadata checks: FAIL"
failures.each { |failure| warn "- #{failure}" }
exit 1
