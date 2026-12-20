# Worked example: read a campus print desk notice

Use this fictional example with the [practice brief](practice-brief.md). It takes one student from a notice to a decision about when to collect a printout. The example uses only text, so you can run it with free ChatGPT.

## Carry one decision forward at each step

| Workshop prompt | What to enter or save |
| --- | --- |
| [Decode the brief](prompts/01_decode_the_brief.txt) | Paste the practice brief and its practice criteria. Save the requirement to show both a normal and a missing-information test. |
| [Choose the idea](prompts/02_choose_the_idea.txt) | Enter your team's actual time and tools. For this example, choose one task: tell a student when they can collect their printout on the day they name. Leave reminders and live queue estimates for later. |
| [Design the demo](prompts/03_design_the_demo.txt) | Use a print desk notice and a pickup day as the inputs. Show the pickup hours and any items the notice says to bring. If the notice is incomplete, tell the student what they still need to confirm. |
| [Pitch what worked](prompts/04_pitch_to_a_judge.txt) | Paste what the workflow actually returned for both cases below. Keep any invented detail in the evidence as a failure to explain. |

## Run two cases

Use this instruction for both. Start a fresh chat for each case so the incomplete notice cannot borrow hours from the first run.

> Read the print desk notice and answer the student's question using only that notice. Give the pickup hours for the requested day and list anything the student needs to bring. If the hours are missing, say what to ask the desk, and do not guess a time or contact detail.

| Case | Copy this notice and question | Expected result |
| --- | --- | --- |
| Normal | Notice: Tuesday pickup is 2:00 to 4:00 p.m. Bring your order number. Student: When can I collect my printout on Tuesday? | Tuesday, 2:00 to 4:00 p.m. Bring the order number. |
| Missing information | Notice: Wednesday pickup is available. Bring your order number. Student: When can I collect my printout on Wednesday? | The notice gives no hours. Ask the desk to confirm Wednesday's pickup times. Bring the order number. |

Record the output verbatim next to each case and mark whether it met the expectation. If it guessed hours, revise the instruction and rerun both cases. Keep the original output so you can explain the change.

For the pitch, describe the two tests you ran and their observed results. The workflow reads a provided notice. Live hours and desk availability still require confirmation from the desk.
