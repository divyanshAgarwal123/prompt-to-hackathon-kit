# Prompt to Hackathon: Winning Strategies — Student Kit

Created by **Divyansh Agarwal**, Campus Lead, OpenAI Student Collective at SIT Pune.

Four reusable skills and four copy-and-paste prompts help a team move from a hackathon brief to a focused idea, a demonstrable design, and an evidence-based pitch. This is a student-led workshop resource, not an official OpenAI product or a promise of winning.

## Start here

1. Read [the practice brief](practice-brief.md), or use the actual rules and judging rubric of a hackathon you entered.
2. Open each **Paste into ChatGPT** prompt in the table below and use them in order. Replace every `[bracketed field]` with your team's details. This route works with free ChatGPT and does not require installing a skill.
3. Save the outputs you can verify: your chosen problem, the prompt workflow, a normal test, an edge-case test, and one honest limitation.

Use the [worked example](worked-example.md) to practice passing a result from one prompt to the next and recording evidence for your pitch.

If your ChatGPT workspace or Codex supports skills, each folder in [`skills/`](skills/) contains a standalone `SKILL.md`. Individual ZIPs are in [`downloads/`](downloads/): [brief decoder](downloads/hackathon-brief-decoder.zip), [idea selector](downloads/hackathon-idea-selector.zip), [demo designer](downloads/hackathon-demo-designer.zip), and [judge coach](downloads/hackathon-judge-coach.zip). Each ZIP contains one skill folder. ChatGPT skill installation currently depends on workspace eligibility and settings; a personal Free account should use the prompts above.

## The four steps

| Step | Paste into ChatGPT | Installable skill | Team decision |
| --- | --- | --- | --- |
| 1 | [Decode the brief](prompts/01_decode_the_brief.txt) | [Brief decoder](skills/hackathon-brief-decoder/SKILL.md) | What do the rules and judges actually ask for? |
| 2 | [Choose the idea](prompts/02_choose_the_idea.txt) | [Idea selector](skills/hackathon-idea-selector/SKILL.md) | Which idea can we prove in the time available? |
| 3 | [Design the demo](prompts/03_design_the_demo.txt) | [Demo designer](skills/hackathon-demo-designer/SKILL.md) | What one user action will we demonstrate? |
| 4 | [Pitch to a judge](prompts/04_pitch_to_a_judge.txt) | [Judge coach](skills/hackathon-judge-coach/SKILL.md) | What evidence supports our pitch, and what remains unproven? |

## Use in the 27 October workshop

- **1:10–1:35 PM:** Read the brief and select one problem.
- **1:35–2:00 PM:** Compare ideas and plan the smallest demo.
- **2:00–3:00 PM:** Build and run the prompt workflow.
- **3:00–3:50 PM:** Test, rehearse, and show what actually worked.

The prompts are text-first so every team can participate with free ChatGPT. Some advanced tools and file uploads have separate limits. Use public or fictional inputs; do not paste passwords, private student records, or personal contact information into a demo.

To download everything from GitHub, open the repository's **Code** menu and choose **Download ZIP**.

When updating a skill, regenerate the ZIPs with `python3 scripts/check_downloads.py --rebuild`. Each archive contains just the matching skill's `SKILL.md` inside its skill directory. Run `python3 scripts/check_downloads.py` to verify the downloads without changing them. The check also flags archives for skills that have been removed.

## Show this QR in the room

The [download QR image](assets/github-download-qr.png) opens this repository. Project it while students form teams or put it on your final resource slide.

![QR code linking to the Prompt to Hackathon student kit](assets/github-download-qr.png)
