---
layout: post
title: "The Engineer Who Owns the Outcome"
date: 2026-10-10 08:32:00 +0000
author: joeywang
description: "AI can help support teams reply faster, but I’d check which drafts people correct and how often customers have to ask the same question twice."
tags: [ai, career, automation]
categories: [AI, Engineering]
series: "Software Engineering in the LLM Era"
---

<div class="audio-summary">
  <p><strong>Audio summary:</strong> a short spoken version of this post.</p>
  <audio controls preload="metadata">
    <source src="/assets/audio/2026-10-10-the-engineer-who-owns-the-outcome-summary.ogg" type="audio/ogg">
    Your browser does not support the audio element.
  </audio>
</div>

Suppose a support team starts using AI to draft replies. The time to first reply drops. A customer writes back: “That’s what you told me yesterday.”

I can tell you how much sooner we replied. I still don’t know whether we saved that customer any time.

In [an earlier post on the changing developer role](/posts/ai-era-developer-role-coder-to-architect/), I argued that more of my work would go into designing and checking systems. I still think so. But if I asked a model to design a support workflow, I’d expect it to suggest that someone check the replies before we send them. I’d probably suggest the same thing.

What would I do when I noticed that the person checking the replies kept making the same correction?

## Which replies would I let through?

Say the model keeps quoting an old refund policy. As long as someone corrects the draft, the customer gets the right answer. If I only look at the replies we sent, I might decide we can safely take the reviewer out.

I’d want to compare the drafts with what the team actually sent. If we’re still giving the model the old policy, I can fix that and check whether the corrections stop. I’d keep those replies under review until I knew what a wrong answer would cost the customer and how we could put it right.

There’s another possibility. The old policy might still apply to purchases made before the change. Removing it would fix some replies and break others.

I can make the system show which policy it used and flag a case it can’t resolve. I can’t decide what we promised someone who bought the product last month. The support team needs a way to reach whoever can make that decision.

Holding someone accountable for decisions they cannot make is not ownership. It is blame looking for a target.

## What counts as a second contact?

I’d like to know whether fewer customers have to ask the same question twice. I could count replies on the original ticket.

The customer who opens a new ticket because we didn’t help them would look like a success. The one who writes back to say thanks would look like a failure.

I’d sit down with someone from support and read a few conversations together. I’d be particularly interested in the ones my query says we resolved first time. How many of those customers are still asking us for help on another ticket?
