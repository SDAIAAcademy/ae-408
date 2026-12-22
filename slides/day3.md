---
course: "Multimodal and Speech Systems Engineering"
code: "AE-408"
version: "2027.5.0"
deck: "day3"
day: 3
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-408/slides/day3.html"
---

# Multimodal and Speech Systems Engineering

## Day 3: Speaking

A bilingual voice booking line with read-back, turn-taking and tool calls in a latency budget

#### [day3#title] Speaking

*SDAIA Academy · Multimodal and Speech Systems Engineering*

Day 3: A bilingual voice booking line with read-back, turn-taking and tool calls in a latency budget

AI Engineering Track · 4 teaching days + capstone day · 4 sessions · 4 labs · AE-408

#### [day3#agenda] Speaking

*Today*

- **Session 1 · Synthesis and read-back**: Speaking names, numbers, dates and booking codes so that callers hear them right
- **Session 2 · Cascaded versus speech-to-speech**: Where the time to first audio goes in a cascaded agent, and what a speech-to-speech session changes
- **Session 3 · Turn-taking and interruption**: When the caller has finished, when to stop talking, and the trade between cut-ins and slow replies
- **Session 4 · Tool calls during speech**: Confirm the key fields aloud, then call the booking tool, and keep the line from going silent

#### [day3#review-day2] What do you write under the slice?

*Review of Day 2*

**Question:** Telephone clips: WER 0.133 with a 95% interval of 0.085 to 0.186. All clips: 0.089, interval 0.060 to 0.120. What does the report say about telephone callers?

- A. Telephone callers are clearly worse served
- B. Telephone callers are served the same as everyone
- C. Not shown worse on these clips; the slice needs more clips to decide
- D. Nothing: a slice under half of the clips cannot be reported

### Session 1: Synthesis and read-back

#### [day3#s1] Synthesis and read-back

*Session 1*

- Write spoken forms of dates, party sizes and booking codes in Arabic and English
- Chunk a booking code so that it can be heard and repeated
- Score a listening test by category with intervals

Course map: Day 3 of 4, session 1 of 4

#### [day3#spoken-forms] The database holds 2026-12-03. What should the caller hear?

*What the voice is given*

Speech synthesis turns text into audio: the voice says whatever text you give it.

| Field | Stored | English, spoken | Arabic, spoken |
| --- | --- | --- | --- |
| Date | 2026-12-03 | Thursday the third of December | الخميس ثلاثة ديسمبر |
| Party | 7 | seven people | سبعة أشخاص |
| Party | 2 | two people | شخصين |
| Party | 12 | twelve people | اثنا عشر شخصا |
| Date | 2027-01-02 | Saturday the second of January 2027 | السبت اثنين يناير 2027 |

> **Write the words, not the field.** Saying a booking back in words the caller can check is the read-back. Given "2026-12-03", one voice may say a number and another may say digits.

#### [day3#chunk-the-code] Say HTB-4821 so that a caller can write it down

*The booking code*

1. **Stored** HTB-4821
2. **Letters** H, T, B
3. **Digit pairs** four eight, two one
4. **Arabic** إتش، تي، بي، أربعة ثمانية، اثنين واحد

**Chunk it the way people repeat phone numbers.** Each digit is said on its own: "forty-eight twenty-one" makes the caller translate back to digits.

#### [day3#length-rule] How many seconds can a caller hold in memory?

*One confirmation*

> **The course's rule:** at most 12 seconds, with the code last, so it is fresh when the caller writes it down.

| Booking | English (s) | Arabic (s) |
| --- | --- | --- |
| HTB-4821 | 9.93 | 11.04 |
| HTB-1590 | 10.71 | 10.96 |
| HTB-3007 | 10.64 | 10.48 |

#### [day3#listening-test] Where does the read-back help most: dates, numbers or names?

*32 answers in each cell*

| Category | Raw | Read-back | 95% interval, read-back | Shown better? |
| --- | --- | --- | --- | --- |
| Dates | 16/32 | 31/32 | 0.84 to 0.99 | yes |
| Numbers | 16/32 | 32/32 | 0.89 to 1.00 | yes |
| Names | 29/32 | 31/32 | 0.84 to 0.99 | no |

"Raw" is the stored form handed to the voice. Each cell counts the answers that listeners got right.

#### [day3#checkpoint-1] Which read-back?

*Checkpoint*

**Question:** The booking line confirms HTB-1590 for twelve people on 2026-12-11. Which line goes to the voice?

- A. "Friday the eleventh of December, for twelve people. Your code is H, T, B, one five, nine zero."
- B. "2026-12-11, 12 people. Your code is HTB-1590."
- C. "Friday the eleventh of December, for twelve people. Your code is H T B fifteen ninety."
- D. "Your code is H, T, B, one five, nine zero, I repeat, H, T, B, one five, nine zero, for Friday the eleventh, the eleventh, of December, for twelve, twelve people."

#### [day3#lab-3-1] Read-back that callers understand

Lab 3.1 · 25 min

Turn booking confirmations into spoken Arabic and English, synthesise them, and score a short listening test on names, numbers and dates.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-408/blob/main/labs/D3_1_readback.ipynb)

- [ ] Spoken forms of dates, numbers and codes in two languages (10 min)
- [ ] Chunk the booking code for the ear (4 min)
- [ ] Synthesise and check the spoken length (4 min)
- [ ] Listening-test accuracy by category, with intervals (7 min)
- [ ] ✱ Stretch: Spell an unusual name letter by letter and test it again

### Session 2: Cascaded versus speech-to-speech

#### [day3#s2] Cascaded versus speech-to-speech

*Session 2*

- Trace per-stage latency of a cascaded voice agent
- Compute time to first audio at the median and the 90th percentile
- Compare a cascaded and a speech-to-speech design on the same calls

Course map: Day 3 of 4, session 2 of 4

#### [day3#two-designs] There are two ways to build it: several models in a row, or one

*A voice agent*

- **Several in a row.** Detector, recogniser, language model, voice, each passing its result on: a cascaded design. Every stage can be measured, swapped and checked.
- **One model.** Audio in, audio out, with its own turn detection: a speech-to-speech design. Fewer hand-offs and usually a faster first sound. The stages are hidden inside.

> **The booking line today** is cascaded, on hosted open-weight models. Lab 3.2 compares it with a speech-to-speech session.

#### [day3#ttfa-stages] Time to first audio adds every stage before the first sound

*The number that callers feel*

1. **Endpoint** sure the caller stopped
2. **Recogniser** final text
3. **Model** first sentence
4. **Voice** first audio chunk
5. **Network** to the phone

> **Budget: 1,200 ms** from the end of the caller's speech, at the 90th percentile (p90): nine replies in ten are at least that fast. The median is p50.

#### [day3#stage-table] Where does the time go?

*20 turns of the cascade*

| Stage | p50 (ms) | p90 (ms) |
| --- | --- | --- |
| Endpoint | 474 | 504 |
| Recogniser final | 128 | 186 |
| Model first token | 301 | 1,438 |
| Voice first audio | 140 | 164 |
| Network | 54 | 74 |
| **Time to first audio** | **1,552** | **2,628** |

The median turn is over budget, and the tail is twice the budget.

#### [day3#over-budget] What did the slow turns wait for?

*The turns over 1,200 ms*

- **15 / 20** turns over the budget
- **7** of them waited for the full reply before the voice started
- **4** of them called a tool before speaking

> **Recap.** In a tool call the model asks your code to run a function, here to look up or book a visit, and waits for the result.

#### [day3#stream-first-sentence] Start the voice on the first sentence. Is the line inside the budget now?

*No model changed*

|  | p50 (ms) | p90 (ms) | Within budget |
| --- | --- | --- | --- |
| As traced | 1,552 | 2,628 | 5/20 |
| Every turn streamed | 1,228 | 2,362 | 9/20 |

> **324 ms off the median, and still over.** At the 90th percentile the tool turns and the endpoint remain.

#### [day3#s2s-comparison] How much faster is one model, and does it also save the tool turns?

*The same budget, two designs*

| Design | p50 (ms) | p90 (ms) | Within budget | p50 tool turns |
| --- | --- | --- | --- | --- |
| Cascaded | 1,552 | 2,628 | 25% | 2,508 |
| Speech-to-speech | 562 | 1,248 | 85% | 1,266 |

Both trace sets are synthetic. The shape is typical; the numbers are not a benchmark of any product.

#### [day3#what-you-lose] Which of Day 2's measurements can you no longer make with one model?

*The other side of the trade*

- There may be no separate transcript, so no error rate to **slice by dialect** and channel.
- No text to **check before a tool call**: the booking details come straight out of one model.
- One vendor's voice, turn detection and model, **changed together**.
- Usually **priced per minute of audio**; Day 4 compares the cost.

#### [day3#checkpoint-2] What do you fix first?

*Checkpoint*

**Question:** A cascade has a median time to first audio of 1,550 ms. In seven of twenty turns the voice starts only after the model has written the whole reply. What change do you make first?

- A. Swap the recogniser for a faster one
- B. Move the servers closer to the callers
- C. Switch to a smaller language model
- D. Start the voice on the first sentence of the reply

#### [day3#lab-3-2] Where the time goes

Lab 3.2 · 25 min

Trace per-stage latency of a cascaded agent over 20 turns and compare time to first audio with provided traces of a speech-to-speech session.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-408/blob/main/labs/D3_2_latency_trace.ipynb)

- [ ] Read the traces into stages (5 min)
- [ ] Per-stage time and time to first audio, median and 90th percentile (8 min)
- [ ] The same for the speech-to-speech traces (6 min)
- [ ] What streaming the first sentence would save (6 min)
- [ ] ✱ Stretch: Allocate the budget of 1,200 ms across stages and test it

### Session 3: Turn-taking and interruption

#### [day3#s3] Turn-taking and interruption

*Session 3*

- Explain end-of-turn detection by silence and by content
- Count false cut-ins and late or missed turns for a threshold
- Handle a caller who interrupts the agent

Course map: Day 3 of 4, session 3 of 4

#### [day3#end-of-turn] How long a silence may the line wait for, inside 1,200 ms?

*Has the caller finished?*

- After the endpoint, the pipeline takes **620 ms** on the booking line's clock.
- So the silence threshold can be at most **580 ms** before every reply is late.
- Callers pause **up to 1,096 ms** inside a turn, longest before a number or a date.

- caller: can I change · the date to
- pause: a long silence while the caller thinks
- caller: the eleventh

> **What goes wrong.** A threshold short enough for the budget is shorter than the pauses inside turns. The line talks over the caller: a cut-in.

#### [day3#threshold-sweep] Of the three thresholds under 580 ms, which gets the most turns right, and how many?

*48 caller turns, five silence thresholds*

| Item | Value |
| --- | --- |
| 300 ms | 11 ok · 37 cut-ins |
| 400 ms | 21 ok · 27 cut-ins |
| 500 ms | 24 ok · 24 cut-ins |
| 600 ms | 0 ok · 24 late |
| 900 ms | 0 ok · 9 missed |

Late: the reply comes after 1,200 ms. Missed: the caller gave up and spoke again.

**On silence alone, the best threshold gets half the turns right.**

#### [day3#hold-rule] "I want a visit for…" and a pause. Which word tells you to wait?

*Beyond one threshold*

```python
# file: hold.py
HOLD_WORDS = {"for", "on", "to", "and",
              "لعدد", "يوم", "على", "في", "و"}

def hold(text_before):
    last = text_before.split()[-1]
    return 600 if last in HOLD_WORDS else 0
```

Wait longer only when the words say the caller is **mid-phrase**.

- **24 → 32** turns right out of 48 at 500 ms
- **24 → 16** cut-ins

#### [day3#barge-in] The caller makes a sound. Does the line stop or go on?

*The line is speaking*

- **"mm", "aha", إيه.** 120 to 250 ms long. **Go on.** The caller is only listening: a backchannel. Stopping here makes the agent stutter.
- **"No, the eleventh".** 600 ms or longer. **Stop within 300 ms, and listen.** A caller who interrupts the voice is a barge-in.

> **One rule for both.** Stop after 260 ms of continuous caller speech: no false stops on the scripted sounds, and every interruption handled within 300 ms.

#### [day3#checkpoint-3] Why not just wait longer?

*Checkpoint*

**Question:** The booking line cuts in on callers who pause before a date. The pipeline after the endpoint takes 620 ms and the budget is 1,200 ms. A colleague proposes raising the silence threshold from 500 to 900 ms for every turn. What happens?

- A. Fewer cut-ins and no other change
- B. Fewer cut-ins, but every reply is late and some callers give up and speak again
- C. Faster replies, because the recogniser gets more audio
- D. It stops reacting when the caller interrupts

#### [day3#lab-3-3] Tune the end of a turn

Lab 3.3 · 25 min

Tune end-of-turn detection on scripted calls and count false cut-ins and missed turns for each threshold.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-408/blob/main/labs/D3_3_end_of_turn.ipynb)

- [ ] Replay the scripted calls frame by frame (5 min)
- [ ] An end-of-turn rule on silence (7 min)
- [ ] Sweep the threshold: cut-ins against late turns (8 min)
- [ ] Hold the turn when the caller is mid-number (5 min)
- [ ] ✱ Stretch: Stop the agent within 300 ms when the caller talks over it

### Session 4: Tool calls during speech

#### [day3#s4] Tool calls during speech

*Session 4*

- Confirm key booking fields aloud before a write
- Measure the latency a tool call adds to a turn
- Mask a slow tool with a short spoken line without misleading the caller

Course map: Day 3 of 4, session 4 of 4

#### [day3#heard-not-said] Is this booking right?

*Site, date and party are known, so the line books*

**Caller, as heard:** أبي أحجز جولة في شعب النقوش يوم 2026-12-14 لعدد 4 أشخاص

**The booking line:** تم الحجز، رقمه HTB-1408.

> **The caller said the 11th.** An agent that books on what it heard books what the recogniser got wrong, before anyone could notice the 14th.

#### [day3#tool-checks] The booking tool refuses in a sentence the agent can say

*The tool defends itself*

```python
# file: booking tool
def book_visit(site_code, date, party_size, name):
    if site_code not in SITES:
        raise ToolError("that site is not one of ours")
    if d < TODAY:
        raise ToolError("that date has passed")
    if not 1 <= party_size <= 12:
        raise ToolError("a group can be 1 to 12 people")
    if booked(site_code, date) + party_size > 20:
        raise ToolError("that day is full ...")
    return store.add(...)
```

- **Checks the model cannot skip.** Only the tool can refuse invalid arguments. Its error text is written for the caller's ear.
- **What they let through.** The 14th instead of the 11th. It is a valid date, so every check passes.

#### [day3#confirm-then-book] The caller answers "no, the eleventh". Can the line book now?

*The confirmation policy*

1. **1 · Slots full** the facts a booking needs: site, date, party
2. **2 · Read back** in the spoken forms of Session 1
3. **3 · Yes?** a no or a new value goes back to 2
4. **4 · Book** with the confirmed slots

> **Takeaway.** The tool is called with the slots the caller last said yes to, never with older ones.

#### [day3#six-calls] How many of the six end in a wrong booking?

*Six scripted calls, two policies*

| Policy | Intended booking | Wrong booking | Turns per call |
| --- | --- | --- | --- |
| Book when the slots are full | 4/6 | 2 | 1 to 3 |
| Confirm, then book | 6/6 | 0 | 2 to 4 |

Two wrong bookings became two corrections: the 14th for the 11th, and six people for five. The cost is one more turn per call, and two where the caller corrected the line.

#### [day3#tool-latency] The booking tool takes 900 ms. When does the caller hear something?

*One call, the turn that books*

- **1,220 ms** an ordinary turn
- **2,135 ms** the booking turn, silent until the tool returns
- **1,235 ms** the booking turn with a filler line: a short sentence spoken while the tool runs

#### [day3#honest-filler] Which of these may the booking line say?

*While the tool runs*

**Line A:** Your booking is confirmed. تم تأكيد حجزك.

**Line B:** One moment, I am booking that. لحظة، أحجز لك الآن.

**Line B.** A filler says what is happening, never what has not happened yet.

> **One of the six calls shows why.** The day was full and the tool refused. A filler that had already said "confirmed" would have been false.

#### [day3#checkpoint-4] Where does the confirmation go?

*Checkpoint*

**Question:** The booking line has heard: Clay Village, 9 December, six people. The caller meant five. Which sequence prevents a wrong booking?

- A. Book, then read the booking back and cancel it if the caller objects
- B. Book at once: the tool refuses invalid party sizes
- C. Read back "Clay Village, Wednesday the ninth of December, six people", wait for a yes, and read back again after "no, five"
- D. Say "one moment, I am booking that" and book while the caller listens

#### [day3#lab-3-4] A confirmed booking tool

Lab 3.4 · 25 min

Add a booking tool to a provided agent that confirms the key fields aloud before it books, and measure the latency it adds.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-408/blob/main/labs/D3_4_booking_tool.ipynb)

- [ ] The booking tool and its argument checks (5 min)
- [ ] Confirm site, date and party size aloud before the call (8 min)
- [ ] Six scripted calls: no booking without a yes (6 min)
- [ ] Measure the added time and fill the gap (6 min)
- [ ] ✱ Stretch: Make a retried booking safe with an idempotency key

#### [day3#wrap-up] What to carry into the capstone

*Day 3 · Three things to keep*

- **Speak for the ear.** Spoken forms, chunked codes, under 12 seconds, and a listening test by category.
- **Trace before tuning.** Per-stage times at the 90th percentile; stream the first sentence; hold the turn only mid-phrase.
- **Confirm before writing.** Read back, book on a yes with the last confirmed slots, and fill silence only with what is true.

#### [day3#next] Evaluating and choosing: whom to test with, what it costs, what to keep

*Tomorrow · Day 4*

- Keep today's files: the latency trace and the threshold sweep feed tomorrow's decision.
- Think of one caller who would break the booking line. Lab 4.2 plays callers like that.
- Before Session 4, read what the national Deepfakes Guidelines say about permission and labels.
