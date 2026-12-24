# Changes

## 2027.5.1 (2026-12-24)

No slide, lab, data, outcome or question changed.

- The audience line now opens with "Practitioners", the word the Academy uses for people who do, or are training to do, the hands-on work of a field. It said "Specialists". Who the course is for has not changed.

## 2027.5.0 (2026-12-22)

Two changes: the page describes the data as it is, and Lab 2.4 counts every invented text. No checkpoint changed; the answer key of Lab 2.4 gives 7.

- Description and outcome LO2: all data is synthetic. The text no longer promises public-domain photos or public speech recordings. The list of tools names public collections as material for work beyond the labs. Lab 4.1 says that its pool is synthetic too, and that the column `source` only names the kind of clip or photo an item stands for.
- Lab 2.4: the check now finds all 7 invented texts of the fixed windows. It found 6, because a window that touched the end of a detected segment by 0.26 s counted as speech. A window now counts as speech only when it overlaps a segment by more than 0.3 s, longer than the hangover. The gated stream still holds none, and the word error rates (0.714 and 0) stay.
- Day 2: the slide `two-signals-not-one` and its notes give 7 in place of 6.

## 2027.4.0 (2026-12-20)

The course promises only what it has. No slide id, checkpoint key, outcome, lab or data file changed.

- The supervised check is no longer promised, because the course has no paper for it. Its 20% goes to the other two parts in proportion: the capstone repository is now 75% of the result and the live defence 25%. The points inside the rubric stay, and so does passing: 70% overall and at least 60% on the capstone rubric.
- The Day 2 normalisation lab stays AI-off. The README and the notes of `next` (day 1) and of the slide on rule sets (day 2) give the lab's own reason.
- The pre-work stays.

## 2027.3.1 (2026-12-20)

Corrections of fact. No key, data or lab calculation changed.

- Fixed: `two-signals-not-one`, Lab 2.4 and the answer key say that 6 is the number of texts the lab's check flags as written on silence. The check misses a seventh, in the window from 17.5 to 20.0 s; the word error rate of 0.714 counts all seven.
- Fixed: `six-calls` said that confirming costs one turn per call. It costs one more turn, and two in the two calls with a correction.
- Fixed: the notes of `end-of-turn` named the wrong scripted call. The example is the second turn of call T04, with a pause of 828 ms.
- Fixed: the notes of `lab-3-2` blamed the tool turns for the first-token share. It breaks in 13 turns, and 4 of them are tool turns.
- Fixed: the notes of `corpus-or-mean` (clips of 8 to 12 words, not 6 to 12), `one-word-many-spellings` (one form is not in the clips) and `rules-can-hide-errors` (the cell adds six words to the vocabulary).
- Fixed: the question that measured invented litter is neutral. The notes of `probes-find-invented-objects` and `questions-that-presume`, practice question `q-d1-probe` and checkpoint answer 3 of Lab 1.3 no longer call it a presuming one.
- Fixed: practice question `q-d2-rules-first` names all the rules behind its figures.
- Changed: the stems of practice question `q-d2-silence` and of `checkpoint-4` on Day 2 now rule out a lower threshold and a filter for one phrase. The keys are the same.
- Changed: one reason in `checkpoint-4` on Day 3 is shorter, so that the answered slide fits.
- Changed: `labs/README.md` says that the solutions are saved without outputs.

## 2027.3.0 (2026-12-20)

Pacing revision: the course now stands on its own, names each term only when the room needs it, and shows its points step by step.

- Added: two slides on Day 1, `course-map` (the week on one page) and `course-assumes` (what the course expects you to know). Every other slide keeps its id, its outcome and its place.
- Changed: each term is defined once, on the slide where it is first needed (53 terms, listed in `course.json` under `terms`). Earlier slides no longer use a term before its definition.
- Changed: content slides show their points in steps, five at most, and the notes say what each press shows and what to ask first. Headings that gave the answer away are now neutral or questions.
- Changed: wording on all four days is tighter or plainer, so that each day stays within its time. Two figures changed, the latency ratio and the monthly cost listed below.
- Changed: other courses are named only as places to go deeper, and lab numbers moved from the slides to the notes.
- Changed: some table rows are in a new order, so that the order does not give the result away.
- Changed: the closing slide names two courses to take next, AE-403 and AE-407.
- Changed: wording in one practice question (`q-d1-cer`) and in the text of Labs 1.2, 1.4 and 2.2. No key or data changed, and no code in these three labs.
- Fixed: `tokens-cost-time` gave the latency ratio of 1280 against 320 as 2.4; 1,026 ms against 418 ms is 2.5. The measured times are unchanged.
- Fixed: `open-against-hosted` said that the two models differ most on the judged fields. The gap on the people count is as wide as the gap on severity, and the slide now says so.
- Fixed: Lab 4.3 worked out the cascade's monthly cost from the rounded cost per call (15,660 SAR); it now uses the unrounded figures and gives 15,652 SAR, as do the notes of `cost-per-call`. The cost per call, the break-even and the fingerprint are unchanged.
- Fixed: the first condition on `decision-record` and in Lab 4.3 was already met by the measured figures. It is now a p90 still over 1,200 ms at the end of the pilot.

## 2027.2.0 (2026-12-14)

- Changed: the prerequisites are now AE-202 Deep Learning and Generative AI Fundamentals, AE-310 Model Adaptation: Fine-Tuning, Distillation and Small Models, and AE-303 Evaluation-Driven Development for Language Model Applications, in place of AE-301, which leaves the path. The slides and notes that cited AE-301 or AE-302 for tokens, structured outputs or prompt injection now cite AE-202, AE-203, AE-207 and AE-308.
- Changed: `image-becomes-tokens` (day 1, session 1) is a recall of AE-202's visual tokens; the session starts where AE-202 ends, with the pixels you send setting the count and the cost.
- Changed: `one-word-many-spellings` (day 2, session 2) is a recall of AE-202's Arabic normalisation; the session spends its time on what the rules do to a word error rate and on the rules that hide real errors.
- Changed: `resample-clips` (day 2, session 3), `targets-first`, `hold-out` (day 4, session 1), `grade-the-store` and `after-the-fix` (day 4, session 2) recall AE-303's bootstrap, golden sets, outcome grading and regression suites in one line each, instead of teaching them again.
- Added: twenty exam-style practice questions, one for each teaching session and four more, from direct questions to cases with figures to work out, two of them with two right answers.
- Tightened: in the existing practice questions the right answer is spread over all four positions, and the wrong options are as long and specific as the right one; every key keeps its meaning and no explanation changed.
- Case study: the authority and its two services are described instead of named (a fictional authority that runs twelve heritage sites and trails; the photo-reporting service and the booking line). The booking line's module is now `labs/booking_line.py` (`import booking_line as R`, agent class `BookingLine`), and the disclosure lines of Lab 4.4 name the service by what it is (English 5.0 s on the stand-in estimate, Arabic 4.5 s).
- Fixed: the Look-at text and checkpoint answer 2 of Lab 2.2 named digits as the second-largest cut; the ablation gives diacritics (0.186), then alef (0.083) and alef maqsura (0.059), with digits last (0.025), as the slide `which-rule-moved` shows.
- Changed: Lab 2.2 reuses the AE-202 normaliser. The six letter and digit rules of AE-202 Lab 3.1 are supplied as one function each; participants add only what speech transcripts need (punctuation, the alef wasla ٱ, the dagger alef U+0670) in 4 minutes, and task 3 (now 11 minutes) adds a second score: booking words (numbers and site names) under the light rules, B 13 of 108 wrong against 21 for A, with 6 of B's 13 forgiven by the full rules. The session outcomes, the lab summary and steps, `rules-as-code`, the AI-off and supervised-check notes (day 1 and day 2), the checkpoint of the lab, the rules file (which now records the second score) and the answer key follow.
