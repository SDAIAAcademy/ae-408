# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "pillow>=11.0", "pydantic>=2.12", "jiwer>=4.0", "openai>=2.0", "python-dotenv>=1.1"]
# ///
# %% [markdown]
# # Lab 2.2 · Rules before rates
#
# Day 2 · Session 2 (Normalisation decides the error rate) · 25 min. **AI off**: no assistant writes your rules or computes your rates.
#
# Lab 2.1 ranked whisper-large-v3 far ahead of whisper-large-v3-turbo. Before the director of visitor services signs anything, you state the
# Arabic normalisation rules explicitly, recompute the error rates under three rule sets, and see whether the ranking
# survives. The letter and digit rules are the normaliser you wrote in AE-202 Lab 3.1, supplied here as one function per
# rule; you add what speech transcripts need. The rules file you save is the one the capstone report cites.
#
# **Reference state.** `data/clips.jsonl` with both recorded transcripts. Nothing from Lab 2.1.
#
# **Tasks**
# - [ ] 1 · Take the AE-202 rules and add what speech needs: punctuation, ٱ and U+0670 (4')
# - [ ] 2 · Recompute error rates under three rule sets (7')
# - [ ] 3 · Which rule moved the rate, the ranking, and a second score on booking words (11')
# - [ ] 4 · Save the rules file the report will cite (3')
# - [ ] ✱ Stretch · Find a pair of words the rules merge that mean different things

# %%
import os, sys, subprocess
from pathlib import Path

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    REPO_URL = "https://github.com/SDAIAAcademy/ae-408.git"
    if not Path("/content/ae-408").exists():
        subprocess.run(["git", "clone", "-q", REPO_URL, "/content/ae-408"], check=True)
    os.chdir("/content/ae-408/labs")
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", "requirements-colab.txt"], check=True)
else:
    while not Path("trails.py").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

import json
import re
import unicodedata

import jiwer
import pandas as pd

import trails as U

clips = U.clips()[:U.pick(50, 20)]
REFS = [c["reference"] for c in clips]
HYPS = {"A": [c["whisper-large-v3"] for c in clips], "B": [c["whisper-large-v3-turbo"] for c in clips]}
print(len(clips), "clips")

# %% [markdown]
# ## 1 · The rules (4')
#
# The six rules below are the normaliser you wrote in AE-202 Lab 3.1, split into one function per rule so that each can
# be switched on and off. They were written for catalogue text. Speech transcripts need three more things:
#
# | Rule | What it adds | Example |
# |---|---|---|
# | `punct` | turns punctuation into spaces and squeezes spaces: recognisers write commas and full stops | `نعم، شكرا.` → `نعم شكرا` |
# | `alef` | AE-202's rule, plus the alef wasla ٱ that some recognisers write | `ٱلحجز أبي` → `الحجز ابي` |
# | `diacritics` | AE-202's rule, plus the dagger alef U+0670 | `هٰذا ابَي` → `هذا ابي` |
#
# ✏️ **Exercise** · Write `punct`, `alef` and `diacritics`. Each takes a string and returns a string; `alef` and
# `diacritics` may call the AE-202 versions.

# %%
# Supplied: the normaliser of AE-202 Lab 3.1, one function per rule.
def diacritics_ae202(t):
    return re.sub("[\u064b-\u0652]", "", t)  # short vowels, tanween, shadda, sukun


def tatweel(t):
    return t.replace("\u0640", "")


def digits(t):
    return t.translate(str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789"))


def alef_ae202(t):
    return re.sub("[أإآ]", "ا", t)


def maqsura(t):
    return t.replace("ى", "ي")


def ta(t):
    return t.replace("ة", "ه")


# %%
def punct(t):
    # BEGIN SOLUTION
    return " ".join(re.sub(r"[^\w\s]", " ", t).split())
    # END SOLUTION


def alef(t):
    # BEGIN SOLUTION
    return alef_ae202(t).replace("ٱ", "ا")
    # END SOLUTION


def diacritics(t):
    # BEGIN SOLUTION
    return diacritics_ae202(t).replace("\u0670", "")
    # END SOLUTION


# %%
TESTS = {"punct": ("نعم، شكرا.", "نعم شكرا"), "alef": ("ٱلحجز أبي إلى", "الحجز ابي الى"),
         "diacritics": ("هٰذا ابَي", "هذا ابي")}
FALLBACK = {"punct": lambda t: " ".join(re.sub(r"[^\w\s]", " ", t).split()),
            "alef": lambda t: alef_ae202(t).replace("ٱ", "ا"),
            "diacritics": lambda t: diacritics_ae202(t).replace("\u0670", "")}
RULES = {"tatweel": tatweel, "digits": digits, "maqsura": maqsura, "ta": ta}
for name, (src, want) in TESTS.items():
    fn = globals()[name]
    try:
        ok = fn(src) == want
    except NotImplementedError:
        fn, ok = FALLBACK[name], None
    RULES[name] = fn
    print(f"{name:10s}", "✅" if ok else ("✏️ not done yet: using the reference" if ok is None else "❌ " + fn(src)))
U.check(all(RULES[n](s) == w for n, (s, w) in TESTS.items()), "the three speech rules pass their examples")
U.check(RULES["diacritics"]("ابَي") == "ابي" and RULES["alef"]("أبي") == "ابي", "the AE-202 rules still apply inside them")

# %% [markdown]
# ## 2 · Three rule sets (7')
#
# ✏️ **Exercise** · `normalise(text, names)` applies the named rules in order (always lower-casing and squeezing
# spaces). Then compute the corpus WER of both recognisers under three sets:
# `none` = [], `light` = diacritics, tatweel, digits, punct, and `full` = light plus alef, maqsura, ta.

# %%
SETS = {"none": [], "light": ["diacritics", "tatweel", "digits", "punct"],
        "full": ["diacritics", "tatweel", "digits", "punct", "alef", "maqsura", "ta"]}


def normalise(text, names):
    # BEGIN SOLUTION
    t = unicodedata.normalize("NFKC", text).lower()
    for n in names:
        t = RULES[n](t)
    return " ".join(t.split())
    # END SOLUTION


def wer_under(names, r):
    return jiwer.wer([normalise(x, names) for x in REFS], [normalise(x, names) for x in HYPS[r]])


# %%
try:
    normalise("x", [])
except NotImplementedError:
    def normalise(text, names):
        t = unicodedata.normalize("NFKC", text).lower()
        for n in names:
            t = RULES[n](t)
        return " ".join(t.split())
table = pd.DataFrame({s: {U.ASR_MODELS[r]: round(wer_under(names, r), 3) for r in ("A", "B")} for s, names in SETS.items()})
print(table.to_string())
U.check(abs(table.loc[U.ASR_MODELS["B"], "full"] - U.wer(REFS, HYPS["B"], "full")) < 0.002, "full rules agree with the course reference")

# %% [markdown]
# ## 3 · Which rule moved the rate, and a second score (11')
#
# ✏️ **Exercise (a)** · Starting from `none`, add one rule at a time (in the order of `full`) and record recogniser B's WER
# after each. Which rule cut the most? Does the ranking of A and B change, and under which set?

# %%
def ablation(r="B"):
    rows, names = [], []
    # BEGIN SOLUTION
    rows.append({"after": "nothing", "wer": round(wer_under([], r), 3)})
    for n in SETS["full"]:
        names.append(n)
        rows.append({"after": "+ " + n, "wer": round(wer_under(names, r), 3)})
    # END SOLUTION
    return pd.DataFrame(rows)


# %%
try:
    steps = ablation("B")
except NotImplementedError:
    steps = pd.DataFrame([{"after": "+ " + "+".join(SETS["full"][:k]) if k else "nothing", "wer": round(wer_under(SETS["full"][:k], "B"), 3)}
                          for k in range(len(SETS["full"]) + 1)])
steps["cut"] = (-steps.wer.diff()).round(3)
print(steps.to_string(index=False))
better = {s: min(("A", "B"), key=lambda r: wer_under(SETS[s], r)) for s in SETS}
print("better recogniser under each set:", {s: U.ASR_MODELS[r] for s, r in better.items()})
U.check(better["none"] != better["full"], "the ranking changes between raw text and full normalisation")

# %% [markdown]
# 🔍 **Look at** the order: the rules that remove spelling variation (diacritics, hamza on alef, final ى) carry most of B's
# "errors". None of them is something a caller hears. A report that does not state its rules cannot be compared with
# anyone else's.

# %% [markdown]
# ✏️ **Exercise (b)** · The letter rules forgive spelling, and they would also forgive a wrong word (على and علي merge).
# The words that drive a booking are the numbers and the words of the site names. Score them a second way: under the
# `light` rules, count for each recogniser the booking words of the references that its transcript does not get exactly
# right. `matched(ref, hyp)` gives the positions of the reference words that the alignment marks as equal.

# %%
def matched(ref, hyp):
    """Positions of the reference words that the word alignment marks as equal."""
    out = jiwer.process_words(ref, hyp)
    return {i for ch in out.alignments[0] if ch.type == "equal" for i in range(ch.ref_start_idx, ch.ref_end_idx)}


def site_words(names):
    """The words of the twelve site names, normalised with the same rules."""
    return {w for _, ar in U.SITES.values() for w in normalise(ar, names).split()}


def booking_errors(r, names=SETS["light"]):
    """(wrong, total): booking words (numbers and site-name words) of the references that recogniser r misses."""
    wrong = total = 0
    # BEGIN SOLUTION
    sites = site_words(names)
    for ref, hyp in zip(REFS, HYPS[r]):
        rn, hn = normalise(ref, names), normalise(hyp, names)
        ok = matched(rn, hn)
        for i, w in enumerate(rn.split()):
            if any(c.isdigit() for c in w) or w in sites:
                total += 1
                wrong += i not in ok
    # END SOLUTION
    return wrong, total


# %%
def _booking_errors(r, names=SETS["light"]):
    sites, wrong, total = site_words(names), 0, 0
    for ref, hyp in zip(REFS, HYPS[r]):
        rn = normalise(ref, names)
        ok = matched(rn, normalise(hyp, names))
        flags = [i not in ok for i, w in enumerate(rn.split()) if any(c.isdigit() for c in w) or w in sites]
        wrong, total = wrong + sum(flags), total + len(flags)
    return wrong, total


try:
    second = {r: booking_errors(r) for r in ("A", "B")}
except NotImplementedError:
    booking_errors = _booking_errors
    second = {r: booking_errors(r) for r in ("A", "B")}
forgiving = {r: booking_errors(r, SETS["full"]) for r in ("A", "B")}
for r in ("A", "B"):
    (w, n), (wf, _) = second[r], forgiving[r]
    print(f"{U.ASR_MODELS[r]:24s} full-rule WER {wer_under(SETS['full'], r):.3f} | booking words wrong, light rules: "
          f"{w} of {n} ({w / n:.3f}); under the full rules {wf}")
U.check(second == {r: _booking_errors(r) for r in ("A", "B")}, "the second score agrees with the reference count")
U.check(all(forgiving[r][0] <= second[r][0] for r in ("A", "B")), "the letter rules can only forgive booking words")

# %% [markdown]
# 🔍 **Look at** the two scores side by side. On the 50 clips B still gets fewer booking words wrong (13 of 108
# against 21; A misses 6 of the 15 booking numbers, B 3), so the flip of task 2 holds where a booking is decided. The
# full rules would forgive 6 of B's 13: here all six are spellings such as ممشي for ممشى, but only a person reading the
# list can say so. Report both numbers.

# %% [markdown]
# ## 4 · The rules file (3')
#
# ✏️ **Exercise** · Save `normalisation_rules.json` with the rule set you will report (name, the rules in order, one
# line per rule saying what it does) and the WER of both recognisers under it.

# %%
DESCRIBE = {"diacritics": "remove short vowels, shadda, sukun (U+064B to U+0652, U+0670)", "tatweel": "remove U+0640",
            "digits": "Arabic-Indic digits to Western digits", "punct": "punctuation to spaces",
            "alef": "أ إ آ ٱ to ا", "maqsura": "final ى to ي", "ta": "ة to ه"}


def save_rules(set_name):
    # BEGIN SOLUTION
    doc = {"rule_set": set_name, "lowercase": True, "rules": [{"name": n, "does": DESCRIBE[n]} for n in SETS[set_name]],
           "wer": {U.ASR_MODELS[r]: round(wer_under(SETS[set_name], r), 3) for r in ("A", "B")}, "clips": len(clips),
           "booking_words_light_rules": {U.ASR_MODELS[r]: {"wrong": second[r][0], "of": second[r][1]} for r in ("A", "B")}}
    path = U.artifacts("D2_2") / "normalisation_rules.json"
    path.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    return path
    # END SOLUTION


# %%
try:
    path = save_rules("full")
except NotImplementedError:
    path = U.artifacts("D2_2") / "normalisation_rules.json"
    path.write_text(json.dumps({"rule_set": "full", "rules": SETS["full"]}, ensure_ascii=False), encoding="utf-8")
print(path.read_text(encoding="utf-8")[:400])
U.check(path.exists(), "rules file saved")

# %% [markdown]
# ## ✱ Stretch · A rule that hides a real error
#
# The `ta` rule merges ة and ه, and `maqsura` merges ى and ي. Find pairs in the references whose words become equal
# after the full rules but differ before: each is a place where a real recognition error would now be forgiven.

# %%
# BEGIN SOLUTION
vocab = sorted({w for r in REFS for w in r.split()} | {"علي", "على", "جوله", "جولة", "مره", "مرة"})
seen = {}
for w in vocab:
    seen.setdefault(normalise(w, SETS["full"]), set()).add(w)
print([sorted(v) for v in seen.values() if len(v) > 1])
# على (on) and علي (the name Ali) merge: "the booking on X" and "the booking of Ali" now score the same.
# END SOLUTION

# %% [markdown]
# ## Checkpoint
#
# 1. Under raw text which recogniser wins, and under the full rules?
# 2. Which single rule cut B's error rate most?
# 3. Name one rule you would not apply when the transcript feeds a booking, and why.
# 4. On the booking words under the light rules, which recogniser makes fewer errors, and how many of its errors would
#    the full rules forgive?
#
# <details><summary>Answers</summary>
#
# 1. A on raw text (0.213 against 0.517 on the full set); B under the full rules (0.089 against 0.160).
# 2. Read the `cut` column; on the full set it is the diacritics rule (0.186), followed by alef (0.083) and alef maqsura (0.059); digits cut least (0.025).
# 3. Merging ى and ي can hide the difference between على (on) and علي (Ali): for names, keep it in a second score.
# 4. B: 13 of 108 booking words against 21 for A. The full rules would forgive 6 of B's 13, all spelling variants here.
# </details>
#
# **Carry forward.** `artifacts/D2_2/normalisation_rules.json`; the course's reference rules are `trails.normalise`.
