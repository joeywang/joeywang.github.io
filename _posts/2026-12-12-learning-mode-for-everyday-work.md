---
layout: post
title: "I Want a Learning Mode for Everyday Work with AI"
author: joeywang
description: "Let me have the first go at an idea, a design or a rollout plan. Then ask me the question that might change my mind."
tags: [ai, learning, software-engineering]
categories: [AI, Engineering]
date: 2026-12-12
---

If I ask AI for three ways to solve a problem, I’ll probably have an opinion about all three. I may even have a good reason for rejecting two of them.

What I can’t tell you is whether I’d have come up with a fourth idea if I’d given myself ten minutes before asking.

That bothers me more than getting a wrong answer. I know what to do with a wrong answer once I spot it. It’s much harder to notice that I’ve spent the whole afternoon making sensible decisions inside somebody else’s idea of the problem.

Even asking AI to give me an outline for this article involves a decision. Start with the research and I’m writing about whether AI affects our ability to think. Start with the fourth idea and I’m writing about something I’d like to keep doing tomorrow morning.

I asked AI to help research, write and review this piece. The part I wanted to bring to it was a fairly selfish question. If I spend every day helping an AI agent get better at my job, when do I get to practise?

## Let me have a go at the rollout

Suppose we’re adding an email reminder for people who haven’t finished a course. I’d be quite happy for an agent to find where we send mail, check how we handle unsubscribes and show me the tests. It can do all of that while I think about how to introduce the reminder.

My first attempt might be to switch it on for one class, check the emails and then gradually include more classes. If anything looks wrong, turn it off.

Here’s where I’d like the agent to interrupt me.

> A learner finishes the course after we queue the reminder but before we send it. Should they still get the email?

Of course not. Imagine spending Sunday evening finishing the last exercise and waking up on Monday to an email telling you to get on with it.

I’d drawn the system as a scheduled job that finds eligible learners and hands a list of addresses to a mailer. Now I want to give the mailer a learner and a course, and have it check completion again just before sending. There’s still a small gap between that check and the email leaving us. I’d like to know how late the completion data itself can be before I make any promises.

I’d also change the rollout. I’d start with a test class and queue reminders without delivering them. Mark one learner as finished while the reminders are waiting. At send time, check that the mailer drops that reminder and still prepares the others. If it doesn’t, trace when the completion becomes visible to the mailer. Then test the off switch with reminders already in the queue. Stopping tomorrow’s scheduled job won’t necessarily stop today’s mail.

An agent could have given me that design straight away. I might have read it, agreed with every word and learnt something. What I’d have missed was finding out exactly where my own design fell short. I’d thought about how many people might get the wrong email before I’d thought about what made the email wrong.

## Where I’d put learning mode

[ChatGPT’s study mode](https://openai.com/index/chatgpt-study-mode/) already offers step-by-step help instead of going straight to the answer. I’d like that choice much closer to the work. Right next to “write the rollout plan”, I’d like “let me try the rollout plan”. The agent can get on with the rest.

There’s some evidence for making that distinction. In [a high school maths experiment](https://www.pnas.org/doi/10.1073/pnas.2422633122), students with a standard chat-style AI tutor did better during practice but worse on the subsequent unaided exam than students who practised without it. With a tutor designed to give hints, the researchers found no statistically significant difference from the control group on that exam.

That was maths in one school. I wouldn’t use it to predict how well an engineer will design a mailer. I do like the idea of looking at what happens *after* the help goes away.

A [study of AI-generated writing plans](https://arxiv.org/html/2601.18033v1) found an interesting wrinkle. Participants rated “what if” questions as more helpful, but those prompted to examine assumptions were less likely to rely on a faulty plan than those given the “what if” questions. I’d happily spend half an hour discussing possible disasters. It might be more useful to finish one sentence: “This plan works as long as the list of recipients stays correct until we send the mail.”

For now I can ask for this in plain English:

> I want to practise this decision. Show me the facts you’ve found, but hold off on recommending a solution. Ask for my rough idea first. Pick one assumption in it and give me a case where it might fail. Let me revise it before you show me what you’d do differently.

I don’t want to sit an exam every time I open my laptop. If I’m stuck, show me a worked example. If the wrong emails are already going out, help me stop them. Most days I’d be happy to pick one small part of the work that I still want to be good at and take the first turn there.

The next day, suppose the request is to send a certificate to everyone who completed a course. I could copy yesterday’s design and check the learner’s current status just before sending.

But what if the learner has already started the course again? Their status now says “in progress”. Do we still owe them a certificate for the first time they finished?

If that occurs to me before I open the chat, I’ve got something out of yesterday’s work.
