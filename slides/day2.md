---
course: "Multimodal and Speech Systems Engineering"
code: "AE-408"
version: "2027.4.0"
deck: "day2"
day: 2
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-408/slides/day2.html"
---

# Multimodal and Speech Systems Engineering

## Day 2: Listening

Speech recognition measured by dialect, channel and code-switching, with explicit normalisation

#### [day2#title] Listening

*SDAIA Academy · Multimodal and Speech Systems Engineering*

Day 2: Speech recognition measured by dialect, channel and code-switching, with explicit normalisation

AI Engineering Track · 4 teaching days + capstone day · 4 sessions · 4 labs · AE-408

#### [day2#agenda] Listening

*Today*

- **Session 1 · From waveform to text**: How recognisers turn audio into words, and how word error rate counts their mistakes
- **Session 2 · Normalisation decides the error rate**: Arabic normalisation rules, written down as code, and what each one does to the count
- **Session 3 · Dialects and code-switching**: Error rates by slice with intervals, so weaker service for some speakers is visible
- **Session 4 · Streaming and silence**: Streaming recognition with voice activity detection, and the text a recogniser writes on silence

#### [day2#review-day1] Which failure is this?

*Review of Day 1*

**Question:** On a photo of an empty trail, the photo-reporting service returns a box labelled litter with high confidence. The reference has no litter. What do you log?

- A. A misplaced box: the box missed the litter
- B. A resolution problem: the photo was sent too small
- C. A prompt injection through the image
- D. An invented object, to be measured with probes on clean scenes

### Session 1: From waveform to text

#### [day2#s1] From waveform to text

*Session 1*

- Describe the path from waveform to features to text in two recogniser families
- Compute word error rate from an alignment of substitutions, deletions and insertions
- Explain why corpus error rate differs from the mean of clip error rates

Course map: Day 2 of 4, session 1 of 4

#### [day2#waveform-to-text] What happens between a voice and its words?

*From sound to text*

The program that turns speech into text is a speech recogniser.

1. **1 · Sample** 16,000 values a second; a telephone line keeps 8,000
2. **2 · Features** a spectrogram: energy by pitch band, one frame every 10 ms
3. **3 · Encoder** turns the frames into vectors
4. **4 · Text** a decoder writes tokens, or a classifier labels each frame

> **Telephone audio** keeps nothing above 4,000 Hz, the upper half of the band. Sounds that differ there are the first to be confused.

#### [day2#recogniser-families] One family writes text; the other labels each frame

*Two families you will meet*

|  | Encoder-decoder (Whisper family) | Encoder with a frame classifier (wav2vec family) |
| --- | --- | --- |
| **Output** | tokens, written like a language model | a letter or a blank for every frame |
| **Strength** | punctuation, numbers, many languages in one model | fast, works on live audio |
| **Typical failure** | fluent text that was never said | misspelled words, no punctuation |
| **In the labs** | whisper-large-v3 and whisper-large-v3-turbo, hosted | named for the capstone |

#### [day2#word-error-rate] How many mistakes are in this transcript?

*Counting mistakes*

- reference: أبي ألغي الحجز رقم 1288 على قلعة النخيل
- recogniser A: اب الغي الحجز رقم 1284 على قلعه النخيل

Four of the eight words changed.

Word error rate (WER) = (S + D + I) / N: words substituted, deleted or inserted, over the words of the reference. Use the alignment with the fewest edits. Here 4 / 8 = 0.5.

Only one of the four, the booking number, changes the booking.

#### [day2#corpus-or-mean] Two errors in 4 words, two errors in 20. What is the rate for both clips?

*Adding up*

- **Mean of clip WERs.** Each clip weighs the same: the short one adds 0.5, the long one 0.1.
- **All words together.** All edits over all reference words is the corpus WER. Every word counts once, so a long clip weighs more.

**Report the corpus rate, and say so.** In the lab the two barely differ, because the clips have similar lengths. On real calls they do.

#### [day2#raw-ranking] Which recogniser makes fewer mistakes?

*50 clips, text as it came*

| Recogniser | WER | CER | S | D | I |
| --- | --- | --- | --- | --- | --- |
| whisper-large-v3 (A) | 0.213 | 0.076 | 82 | 10 | 9 |
| whisper-large-v3-turbo (B) | 0.517 | 0.159 | 235 | 8 | 2 |

> **A looks more than twice as good.** But almost all of B's errors are substitutions. Before you trust this ranking, read them.

#### [day2#checkpoint-1] How does this count?

*Checkpoint*

**Question:** Reference: "five people on Thursday" (4 words). Transcript: "five people Thursday please". What is the WER?

- A. 0.25: one word is missing
- B. 0.5: one deletion and one insertion over four words
- C. 0.4: two edits over five words
- D. 0.75: three words are out of place

#### [day2#lab-2-1] Two recognisers, 50 clips

Lab 2.1 · 25 min

Run two open-weight recognisers on 50 clips (or replay their recorded transcripts) and compute word error rates with your own alignment and with jiwer.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-408/blob/main/labs/D2_1_two_recognisers.ipynb)

- [ ] Load the clips and their references (4 min)
- [ ] Transcribe with two recognisers, or replay (6 min)
- [ ] Word error rate from your own alignment, checked with jiwer (8 min)
- [ ] Corpus against mean error rate, and the worst clips (7 min)
- [ ] ✱ Stretch: Character error rate beside word error rate for the same clips

### Session 2: Normalisation decides the error rate

#### [day2#s2] Normalisation decides the error rate

*Session 2*

- State the Arabic normalisation rules explicitly, extending the supplied letter rules for speech transcripts
- Recompute error rates under each rule set and explain the change
- Score the booking words without the letter rules, to catch errors a rule would hide

Course map: Day 2 of 4, session 2 of 4

#### [day2#one-word-many-spellings] Would a listener hear the difference in each pair?

*Arabic spelling*

| Variation | Written | Also written | Heard the same? |
| --- | --- | --- | --- |
| Short vowel marks (diacritics) | ابي | ابَي | yes |
| Hamza on alef | أبي | ابي | yes |
| Ta marbuta | جولة | جوله | yes |
| Alef maqsura | على | علي | usually, not always |
| Digits | 1288 | ١٢٨٨ | yes |
| Stretched letters (tatweel) | للاطفال | للـاطفال | yes |

> **Recap.** Rewriting all the spellings of a word to one form, before you compare, is normalisation.

#### [day2#rules-as-code] One function per rule, tested, and a named set you report

*Rules you can cite*

```python
# file: rules.py
# supplied letter rules, plus what speech needs
def alef(t):
    return alef_ae202(t).replace("ٱ", "ا")

def diacritics(t):
    return diacritics_ae202(t).replace("\u0670", "")

SETS = {
  "none":  [],
  "light": ["diacritics", "tatweel", "digits", "punct"],
  "full":  [*light, "alef", "maqsura", "ta"]}
```

- **Light.** Removes what is never a different word: marks, stretching, digit forms, punctuation.
- **Full.** Also merges letter variants. Fairer to spelling, but it can merge two real words.

#### [day2#ranking-flips] A leads on raw text. Who leads under light rules, and who under full?

*The same 50 clips, counted again*

| Rule set | whisper-large-v3 (A) | whisper-large-v3-turbo (B) | Better |
| --- | --- | --- | --- |
| none | 0.213 | 0.517 | A |
| light | 0.213 | 0.264 | A |
| full | 0.160 | 0.089 | **B** |

> **A WER without its rules is not a result.** The same transcripts support either choice.

#### [day2#which-rule-moved] Which rule cuts B's error rate the most?

*Recogniser B, rules added in order*

| Item | Value |
| --- | --- |
| + diacritics | −0.186 |
| + tatweel | −0.042 |
| + digits | −0.025 |
| + alef | −0.083 |
| + maqsura | −0.059 |
| + ta | −0.033 |

From 0.517 with no rules to 0.089 with all seven: **diacritics alone took a third off.** Punctuation changed nothing, because the transcripts had none.

#### [day2#rules-can-hide-errors] Which of these merged pairs could change a booking?

*What the full rules treat as equal*

على and علي · أبغى and أبغي · جولة and جوله

- **The first.** "On" and a man's name: it can change who the booking is for. A rule that forgives spelling can also forgive a wrong word.
- **So report two scores.** The WER under the full rules, and a second score without the letter rules on the words that drive a booking: names, numbers, dates.

#### [day2#checkpoint-2] Which number goes in the report?

*Checkpoint*

**Question:** A vendor quotes a word error rate of 0.09 for Arabic. Your raw measurement of the same model on your clips is 0.52. What do you ask first?

- A. Which model version they used
- B. Whether they used more clips than you
- C. Which normalisation rules they applied before counting
- D. Whether they measured characters instead of words

#### [day2#lab-2-2] Rules before rates

Lab 2.2 · 25 min

Extend the supplied letter rules for speech, recompute the error rates of two recognisers under three rule sets, see the ranking change, and score the booking words without the letter rules. AI off.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-408/blob/main/labs/D2_2_normalisation.ipynb)

- [ ] Take the supplied rules and add what speech needs: punctuation, ٱ and U+0670 (4 min)
- [ ] Recompute error rates under three rule sets (7 min)
- [ ] Which rule moved the rate, the ranking, and a second score on booking words (11 min)
- [ ] Save the rules file the report will cite (3 min)
- [ ] ✱ Stretch: Find a pair of words the rules merge that mean different things

### Session 3: Dialects and code-switching

#### [day2#s3] Dialects and code-switching

*Session 3*

- Slice error rates by dialect, channel and code-switching
- Add clip-level bootstrap intervals to each slice
- Decide which slice differences are real given their size

Course map: Day 2 of 4, session 3 of 4

#### [day2#one-rate-hides-callers] One error rate for the whole line can hide the callers it fails

*Behind the average*

A part of the clips measured on its own is a slice. The booking line has three kinds.

- **Dialect.** Najdi, Hijazi, Gulf, Southern, Modern Standard Arabic, and Egyptian visitors.
- **Channel.** Wideband audio from the app, or an 8 kHz telephone line.
- **Mixed languages.** Arabic with English words inside is code-switching: booking, guide, family ticket, confirm.

> **Before launch,** the director sees the rate of every dialect, not only the average. A group that gets worse service must show in the report.

#### [day2#resample-clips] To build the interval, draw whole clips again, not words

*An interval for each slice*

> **Recap.** A 95% interval is the range the data still allows for the true value. The bootstrap builds it: draw the data again at random, many times, and see how the rate moves.

```python
# file: interval.py
rng = np.random.default_rng(408)
idx = rng.integers(0, n, size=(reps, n))
rates = edits[idx].sum(1) / words[idx].sum(1)
lo, hi = np.percentile(rates, [2.5, 97.5])
```

- **Each draw.** n clips, where a clip can come up twice; then the corpus rate of that draw.
- **Why not words?** Words of one clip share a speaker and a line, so their errors come together. Treating 474 words as independent gives an interval far too narrow.

#### [day2#southern-is-worse] Which slices are worse than the clips as a whole?

*Recogniser B, full rules*

| Slice | Clips | WER | 95% interval | Verdict |
| --- | --- | --- | --- | --- |
| Egyptian | 6 | 0.054 | 0 to 0.135 | not shown worse |
| Hijazi | 10 | 0.095 | 0.034 to 0.162 | not shown worse |
| Southern | 8 | 0.219 | 0.145 to 0.309 | **worse** |
| Telephone | 22 | 0.133 | 0.085 to 0.186 | not shown worse |
| Code-switched | 14 | 0.128 | 0.058 to 0.211 | not shown worse |

Overall 0.089. A slice is "worse" when its whole interval lies above the overall rate.

**Southern speakers are shown worse. The rest cannot be told apart yet.**

#### [day2#minimum-size] 50 clips over 12 cells, and a minimum of six. How many cells can you read?

*Dialect by channel*

**3 / 12** dialect by channel cells with at least six clips

- Set the minimum before you look: here, six clips.
- Southern callers on the telephone: six clips, 0.232. A small cell, but it points the same way as both of its slices.
- Below the minimum, a slice says only that **you need more clips**. Day 4's test set asks for them.

#### [day2#code-switched-words] The caller says "booking" in an Arabic sentence. What comes back?

*English inside Arabic*

- caller said: أبي أسوي booking في قلعة النخيل
- transcript: أبي أسوي بوكنق في قلعة النخيل

- **No spelling rule repairs it.** The English word comes back in Arabic letters. None of the seven rules maps it to "booking".
- **Options.** A mapping list for the service's own English words, the language hint left unset, or both scored.

#### [day2#checkpoint-3] What do you write about this slice?

*Checkpoint*

**Question:** Telephone callers: WER 0.133, 95% interval 0.085 to 0.186, 22 clips. Overall WER 0.089. What does the report say?

- A. Telephone callers get worse service
- B. Telephone callers get the same service as others
- C. Nothing: the slice is too small to report
- D. Higher, but not shown worse: the interval reaches the overall rate; more telephone clips are needed

#### [day2#lab-2-3] Slices with intervals

Lab 2.3 · 25 min

Slice error rates by dialect, channel and code-switched speech, add bootstrap intervals and flag the slices that are worse than the whole set.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-408/blob/main/labs/D2_3_dialect_slices.ipynb)

- [ ] Error rate per dialect, channel and code-switching (7 min)
- [ ] A clip-level bootstrap interval per slice (10 min)
- [ ] Flag the slices that are worse, with a minimum size (5 min)
- [ ] The report table (3 min)
- [ ] ✱ Stretch: Cross dialect with channel and read what the small cells can say

### Session 4: Streaming and silence

#### [day2#s4] Streaming and silence

*Session 4*

- Detect speech frames with an energy-based voice activity detector
- Stream segments to a recogniser and measure when text arrives
- Catch and suppress text produced on silent segments

Course map: Day 2 of 4, session 4 of 4

#### [day2#streaming-pipeline] On a live call, nothing marks where a sentence ends

*A call is not a file*

Sending audio piece by piece, while the caller speaks, is streaming. The line must find the sentences itself.

1. **1 · Frames** 20 ms of audio at a time
2. **2 · Detect** is this frame speech?
3. **3 · Segment** close it after a short wait, the hangover
4. **4 · Recognise** send the segment; text arrives

- **Step 2 has a name.** Voice activity detection (VAD): by energy in the labs, by a small neural detector (Silero VAD) in production.
- **Who spoke when?** That is diarisation (pyannote.audio), for a call with two people on the caller's side.

#### [day2#energy-detector] Where do you put the threshold for speech?

*A detector in a few lines*

| On the synthetic call | dB |
| --- | --- |
| Line noise (the floor) | −50 |
| Hum | −40 |
| Speech peaks | −13 |
| **Threshold** | **−32** |

```python
# file: detector.py
db = 20 * np.log10(rms(frames) + 1e-9)
floor = np.percentile(db, 20)
active = db > floor + 18     # decibels
# keep 200 ms after the last active frame
# merge runs; drop runs under 150 ms
```

Measure from the line's own noise: 18 dB above the floor is over the hum and well under the speech.

#### [day2#text-on-silence] Nobody speaks here. What does the recogniser write?

*The whole call sent*

- 7.5 to 10.0 s: silence
- transcript: اشتركوا في القناة
- 20.0 to 22.5 s: a hum on the line
- transcript: Thank you.

- **How sure was it?** The recogniser also gives its own guess that nobody spoke, the no-speech probability: 0.68 on the silence, 0.42 on the hum.
- **Reported for Whisper.** About 1% of transcriptions held whole invented phrases, more often for speakers with long pauses.
- **Why it matters here.** The booking agent receives this text as if the caller had said it.

#### [day2#two-signals-not-one] Drop text when the no-speech probability is above 0.6. Is that enough?

*Keeping invented text out*

- **0.42** on the hum: the threshold alone lets "Thank you." through
- **6 → 0** texts the lab flags as written on silence, once a detector stands before the gate
- **0.714 → 0** WER of everything the agent received

> **Failure log entry.** Mode: text on silence. Cause: silence and hum sent to the recogniser. Mitigation: detector plus probability gate. Result: flagged texts 6 to 0 on the synthetic call.

#### [day2#hangover-trade] The call has six utterances. How many segments come out with no hangover?

*How long to wait before closing a segment*

| Hangover | 0 ms | 100 ms | 200 ms | 400 ms |
| --- | --- | --- | --- | --- |
| Segments | 48 | 6 | 6 | 6 |
| WER of the stream | 2.76 | 0 | 0 | 0 |
| Text arrives after speech ends | 172 ms | 358 ms | 462 ms | 672 ms |

**The hangover trades broken words against a later reply.** Without it, every dip between syllables closes a segment, and every fragment invites invented text.

#### [day2#checkpoint-4] Where do you stop text on silence?

*Checkpoint*

**Question:** Your gate drops text when the recogniser's no-speech probability is above 0.6. A hum on the line still produces "Thank you." with probability 0.42, and real speech on noisy lines can score as high. What keeps invented text out without losing speech?

- A. Lower the probability threshold to 0.4
- B. A voice activity detector, so that only detected speech is sent at all
- C. A larger recogniser
- D. A filter that deletes the phrase "Thank you."

#### [day2#lab-2-4] Text on silence

Lab 2.4 · 25 min

Stream a synthetic call through voice activity detection to a recogniser and catch the text it produces on silent segments.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-408/blob/main/labs/D2_4_streaming_silence.ipynb)

- [ ] An energy detector over 20 ms frames (8 min)
- [ ] Stream speech segments and time the partial results (6 min)
- [ ] Catch text produced on silent segments (7 min)
- [ ] Count before and after the gate (4 min)
- [ ] ✱ Stretch: Tune the hangover and see what it does to cut-off words

#### [day2#wrap-up] What to carry into the capstone

*Day 2 · Three things to keep*

- **Rules before rates.** Write the normalisation as code, report the set, and score names and numbers separately.
- **Slices with intervals.** Resample clips, set a minimum size first, and write "not shown worse", never "the same".
- **Silence is an input.** Detect speech before recognising it, and gate on a second signal.

#### [day2#next] Speaking: say a booking back, answer in time, and know when to talk

*Tomorrow · Day 3*

- The budget is 1,200 ms from the end of the caller's speech to the first audio of the reply.
- Think of one number, one date and one name a caller must hear right.
- With a free Groq key, Lab 3.1 can speak the confirmations in a Saudi Arabic voice.
