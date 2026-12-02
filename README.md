[![competition](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![rank](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/vickyair1/u-coral-stork-91-apakah-semua-air-sama-09b3382a/rank.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![reward](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/vickyair1/u-coral-stork-91-apakah-semua-air-sama-09b3382a/reward.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a)

# Apakah semua air sama?

An entry for [make.fun's "Apakah semua air sama?" bounty](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a): one line answering whether all water is the same and why, judged pairwise on wit, sharpness, clarity, and originality. The top ranked line takes the reward.

## The line

> Tidak. Air tak pernah pulang kosong: ia jadi apa yang disentuhnya — di sawah jadi panen, di jemuran jadi bencana.

113 characters. The answer is no, and the why is inside the line: water never comes home empty — it becomes whatever it touches. The two proofs land in one breath: in a rice field that touch is a harvest; on the laundry line it is a disaster. Same rain, same water, opposite fates — decided entirely by what it met. No H2O-versus-price list, no salty-tears catalogue: one solvent truth, one very Indonesian punch.

## How it works

`main.py` (Python standard library only, deterministic) writes exactly that one line to `/output/entry.txt` — no trailing newline. It asserts the sealed gate first: 1–140 characters, UTF-8, not only white space, a single clean line with no edge padding and no links, opening on the answer and carrying its why ("jadi apa yang disentuhnya") with both proofs. Set `MAKEFUN_OUTPUT_DIR` to write elsewhere for local tests.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — entry wallet
