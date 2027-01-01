# Evals: does the skill beat plain Claude?

Does the skill do better than Claude with no skill? Each of four test prompts was run twice on
Claude Fable 5.2, once with the skill and once without. A separate Claude then graded the
replies against checks written before the runs, without being told which reply was which.

| Test prompt | Checks passed with the skill | Without |
|---|---|---|
| Three names for a cold brew brand | 9 of 9 | 7 of 9 |
| Which of four rename options is strongest? | 8 of 8 | 6 of 8 |
| Name 3 pricing tiers and 5 seasonal flavours | 8 of 8 | 8 of 8 |
| "i need a name for my startup" | 4 of 4 | 4 of 4 |
| **Total** | **29 of 29** | **25 of 29** |
| Average tokens per run | 170,000 | 77,000 |
| Average time per run | 12.6 minutes | 4.1 minutes |

What the results say:

- **The skill adds coverage, not better names.** The four checks Claude failed without it were
  all about what the reply left out: stated assumptions, a written long list, challenger names,
  and a plan for moving users across a rename. On the cold brew prompt both runs picked two of
  the same three names.
- **Two of the four tests show no difference.** Claude handles tiers, flavours and a vague ask
  well on its own.
- **The checks missed the biggest difference, and it went against the skill.** On the rename
  prompt the skill run said no Indian company called Kashly turned up and ranked Kashly first.
  The run without the skill found a live Indian finance app of that name.
- **The skill costs more.** It used about twice the tokens and three times the time. Its replies
  were also longer, at worst 1,760 words against 513 on the rename prompt.

**After that first run** the skill was changed to check the person's own names for collisions
before anything else, and to open any exact-match domain that is already registered. Two checks
were added to the rename test: the reply finds the Kashly conflict, and it is 900 words or
fewer. On those ten checks the first skill run and the no-skill run both score 8. The changed
skill was then run once more on that prompt:

- It found the Kashly trademark and app and led with them, and the reply fell from 1,760 words
  to 1,093.
- It still scored 8 of 10. It was over the length check, and it dropped the plan for moving
  users across.
- It took 32 minutes and 336,000 tokens, more than any other run.

Two small changes made after that re-run have not been tested: a lighter pass for challenger
names, and one line on the transition when the names are for a rename.

Read these numbers as a first look, not proof: one run per test, one model, checks written by
the person editing the skill, and a grader whose web search covers India thinly. One working
file also gave away which run it came from, so the grading was not fully blind.

The test cases are in [`brand-naming/evals/`](../brand-naming/evals), one folder per test, with
the prompt and one file per check. The layout is the one `claude plugin eval` reads, so from
`brand-naming/` you can run `claude plugin eval . --allow-tools Bash Write Edit` in Claude Code.
That starts real, billed model runs. The table above came from the same prompts run by hand
through subagents, not from that command.
