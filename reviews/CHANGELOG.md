# Changes

## 2027.2.0 (2026-12-14)

- Changed: the prerequisites are now AE-202 Deep Learning and Generative AI Fundamentals, AE-310 Model Adaptation: Fine-Tuning, Distillation and Small Models, and AE-303 Evaluation-Driven Development for Language Model Applications, in place of AE-301, which leaves the path. The slides and notes that cited AE-301 or AE-302 for tokens, structured outputs or prompt injection now cite AE-202, AE-203, AE-207 and AE-308.
- Changed: `image-becomes-tokens` (day 1, session 1) is a recall of AE-202's visual tokens; the session starts where AE-202 ends, with the pixels you send setting the count and the cost.
- Changed: `one-word-many-spellings` (day 2, session 2) is a recall of AE-202's Arabic normalisation; the session spends its time on what the rules do to a word error rate and on the rules that hide real errors.
- Changed: `resample-clips` (day 2, session 3), `targets-first`, `hold-out` (day 4, session 1), `grade-the-store` and `after-the-fix` (day 4, session 2) recall AE-303's bootstrap, golden sets, outcome grading and regression suites in one line each, instead of teaching them again.
- Added: twenty exam-style practice questions, one for each teaching session and four more, from direct questions to cases with figures to work out, two of them with two right answers.
- Tightened: in the existing practice questions the right answer is spread over all four positions, and the wrong options are as long and specific as the right one; every key keeps its meaning and no explanation changed.
- Case study: the authority and its two services are described instead of named (a fictional authority that runs twelve heritage sites and trails; the photo-reporting service and the booking line). The booking line's module is now `labs/booking_line.py` (`import booking_line as R`, agent class `BookingLine`), and the disclosure lines of Lab 4.4 name the service by what it is (English 5.0 s on the stand-in estimate, Arabic 4.5 s).
- Fixed: the Look-at text and checkpoint answer 2 of Lab 2.2 named digits as the second-largest cut; the ablation gives diacritics (0.186), then alef (0.083) and alef maqsura (0.059), with digits last (0.025), as the slide `which-rule-moved` shows.
