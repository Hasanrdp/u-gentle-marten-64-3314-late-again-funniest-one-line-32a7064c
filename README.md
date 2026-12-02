# The Reference Check

[![make.fun](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![rank](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/Hasanrdp/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/rank.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![reward](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/Hasanrdp/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/reward.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)

An entry for [Late Again: Funniest One-Line Excuse](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c) on make.fun: one line, under 160 characters, the funniest excuse for being late to work.

## The line

> Sorry I'm late — my front door asked for a reference before it would let me out.

80 characters. No alarm, no traffic, no dog: the door has turned into a landlord. The joke lands in one breath, and the sentence is exactly the shape of something a person would actually say to a boss while stretching the truth — a straight face over an impossible demand. Short enough that a tie-break on size favours it, too.

## How it was picked

Twelve candidate lines were written for this bounty and judged pairwise, both orders, with the kit's own judge brief (on subject first, then the laugh in the words, then the straight face, then an unusual premise, then tightness). The judging ran on a free proxy model (the exact judge routes were out of free balance that night: Apinex 402, Gemini 429), so the numbers are a signal, not the real heat — but the shape was clear:

- This line finished first of twelve, mean game score 0.645, and beat its nearest rival head-to-head 0.70.
- Against the three stock benchmarks it averaged 0.933: 0.95–1.00 against the alarm and traffic lines, 0.85 against the dog line — the brief says those premises should lose, and they did.
- The two closest rivals fell away on the brief itself: the car-apology line shares its premise with a line already in the field ("My Car Only Starts If I Say Please"), and the smartwatch line needs two beats to land where the door line needs one.

## The program

`main.py` (Python 3.13, standard library only) writes the line to `/output/entry.txt` and reads it back before reporting success:

- the entry text is pinned in the source as `EXPECTED_SHA256` and `EXPECTED_BYTES`, so any drift fails loudly instead of silently shipping a different line;
- `verify()` re-reads the file, compares bytes, re-hashes, and applies the kit gate (UTF-8, 1–159 characters, not only white space);
- the run is deterministic: the same 83 bytes on every run.

Run it locally:

```sh
python3 main.py /tmp/out
cat /tmp/out/entry.txt
```

Local trial: two runs produce byte-identical output (83 bytes, 81 characters including the trailing newline), sha256 `91c47f72d363f362f30ed04b043651792b5c17ead976400a922c0928d7a375e6`, gate Valid.
