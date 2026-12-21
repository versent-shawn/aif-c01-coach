# AIF-C01 Coach

A Claude skill that coaches you for the **AWS Certified AI Practitioner (AIF-C01)** exam. Claude writes original exam-style questions on the spot, grades your answers, explains every miss, and tracks your progress across sessions.

Aligned to exam guide **v1.2** (published October 2026), checked 21 December 2026.

## What it does

- **Study plan**: a week-by-week roadmap based on your AWS background, exam date and hours per week.
- **Diagnostic**: 20 questions, weighted like the exam, high-frequency topics first, to find your weak areas.
- **Topic practice**: 5-10 questions on one topic, explained straight away.
- **Mock exam**: 50 questions, matching the 50 scored questions in the real exam (the other 15 are unscored). One question per topic, high-frequency topics first. A full 65-question version is available on request.
- **Explanations**: the key phrases, the scenario, why each option is right or wrong, and a one-line takeaway.
- **Progress indicator**: topic mastery, readiness, latest mock score and your current stage on the roadmap, carried across sessions.

## Install

You need [Claude Code](https://claude.com/claude-code) (or another Claude client that supports skills) and Python 3.9 or later for the progress indicator.

For all your projects:

```bash
git clone https://github.com/versent-shawn/aif-c01-coach.git ~/.claude/skills/aif-c01-coach
```

For one project only (run from the project root):

```bash
git clone https://github.com/versent-shawn/aif-c01-coach.git .claude/skills/aif-c01-coach
```

Start Claude Code and type `/aif-c01-coach`, or just ask for AIF-C01 practice. To update later, `git pull` in that folder.

## Try asking

- "Make me a three-week AIF-C01 study plan. I already have Solutions Architect Associate."
- "Give me a diagnostic."
- "10 questions on RAG and vector stores."
- "Mock exam."
- "How am I doing?"
- "What's the difference between SageMaker Clarify and Model Monitor?"

Your answers, answer keys and progress are saved in `aif-c01-practice/` in the folder you run Claude from. Don't open the `*-key.md` files until you've answered.

## What's inside

```
SKILL.md                    How Claude runs diagnostics, practice, mocks, grading and progress
references/
  blueprint.md              137 exam topics by domain; 52 marked 🔥 as high-frequency
  exam-guide.md             Exam format, v1.2 objectives, study roadmap, exam-day tactics
  domain-1.md ... domain-5.md   Key facts, stem signal → answer tables and traps per domain
  confusables.md            Commonly confused services and concepts
  sample-questions.md       15 original questions that set the style and difficulty bar
scripts/
  progress.py               Progress indicator (run with --selftest to check it)
```

## How the questions are made

Every question is written by Claude from the reference files in this repo, following the exam guide's domains and task statements. The repo contains no real exam questions and no third-party question bank.

AI-written questions can be wrong. If an answer looks off, challenge it: Claude re-checks against the exam guide and AWS documentation, and corrects the key and your score if needed.

## Disclaimer

Not affiliated with or endorsed by Amazon Web Services. AWS and the names of AWS services are trademarks of Amazon.com, Inc. or its affiliates. Exam details change, so confirm the format and scope on the [official certification page](https://aws.amazon.com/certification/certified-ai-practitioner/) before you book.

## Licence

MIT, see [LICENSE](LICENSE).
