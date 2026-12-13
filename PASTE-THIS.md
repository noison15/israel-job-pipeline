# Paste this and you're done

🇬🇧 **English** (this page) · 🇪🇸 [Leer en español](PEGA-ESTO.md)

You don't configure anything yourself. Copy the text below, paste it into
Claude, and it will ask you what it needs and set everything up.

**Before pasting**, just two things:

1. Have the **Claude desktop app** open (claude.ai → Download).
2. Unzip the `israel-job-pipeline` folder and drag it into the conversation, or
   add it with the **+** button → *Add folder*.

If that doesn't work, paste the prompt anyway — Claude will guide you from there.

---

## The prompt

Copy **everything** in the box:

```
I want you to help me find a job in Israel and handle the technical side
yourself. I don't code and this is my first time using an AI for this, so go
step by step and ask me whenever you need something.

I've connected (or am about to connect) a folder called israel-job-pipeline.
Do this in order:

1. Read SKILL.md in that folder and follow its procedure.

2. Check what's missing for this to work properly: connectors, permissions,
   dependencies. Tell me in plain language what I need to turn on and where,
   one step at a time, and wait for me to confirm before moving on.

3. Interview me to build my profile: contact details, what I studied, where
   I've worked and for how long, what languages I speak and at what real
   level, what kind of role I'm after and where. Ask me everything, invent
   nothing. I'll share my CV if I have one, but confirm the details with me
   anyway.

4. With that, create my profile.json and seen.json, and set me up an
   application tracker.

5. When it's all ready, tell me what's configured and what the first step is
   to start searching.

If something can't be done or you're missing a permission, tell me straight
instead of working around it.
```

---

## What happens next

Claude will ask you things like:

- What's your name, phone and email?
- Where do you live, and how far will you commute?
- What did you study, and where?
- How long have you been working, and at what?
- **What's your real Hebrew level?**
- What roles are you targeting?

Answer honestly, especially about Hebrew. If you claim more than you have,
you'll be applied to jobs that screen you out on the first call, and you'll
lose weeks without understanding why.

After that there's nothing left to configure. Whenever you want to search, open
the conversation and say **"search"**.

---

## The second prompt, for searching

Once you're set up, this is the one you'll use from then on:

```
Find new openings that match my profile. Before applying to anything, show me
what passed the filter and also what you rejected, with the reason.
```

And when one looks right:

```
Apply to the one at [company]. Build a CV specific to that posting and tell me
if anything is left for me to do.
```

---

## What you have to do yourself

Claude fills in the forms, but some things it won't do and shouldn't:

- **You tick the captchas.** It'll tell you when it hits one.
- **Sometimes the submit button too.** It'll say so.
- **Salary decisions and interviews** are yours.
- **It won't lie for you.** If you don't have the years they want, the CV
  won't invent them.

Don't leave it running assuming it's progressing: when it reaches a captcha it
stops and waits for you.

---

## If something breaks

Copy the error and paste it with "this failed, fix it." Fastest route, every
time. You don't need to understand what went wrong.
