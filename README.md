# Is the Codeforces rating model honest?

I tested how well Elo-style win probabilities, computed from Codeforces ratings,
predict who finishes higher in a contest. I measured calibration and Brier score
on 288,000 random pairs from 144 recent rated contests, then tried to improve the model.

## Findings

- Stock model (scale 400) is **overconfident**: for rating gaps of 800+ it predicts
  ~99.7% for the favourite, but the favourite actually finishes higher ~87% of the time.
- Raising the scale to ~700 improved the Brier score from 0.1800 to 0.1740 on the full sample
  (always guessing 50% scores 0.25).
- The win rate for the favourite **saturates around 87%**. Past an ~800-point gap, a bigger
  rating lead barely helps. Capping predictions at 88% improved the score further.
- On the 30 newest contests, held out from tuning: **0.1913 (stock) -> 0.1843 (scale 700)
  -> 0.1811 (scale 700 + 88% cap)**.

![Calibration at scale 400 vs 700](figures/calibration.png)

## Method

- Data: Codeforces public API (`contest.list`, `contest.ratingChanges`). 144 rated contests
  from the 150 most recent finished contests as of December 2026.
- For each contest, 2,000 random pairs of participants (ties in rank excluded).
  Prediction = P(A finishes above B) from pre-contest ratings:
  `1 / (1 + 10^((Rb - Ra) / scale))`. Outcome = 1 if A's rank is better.
- Metrics: Brier score (average squared error of the probability) and
  a calibration curve (predicted vs actual frequency in 10 bins).
- Tuning: scale and cap were tuned on the 114 older contests and tested on the 30 newest.

## Results

**Scale sweep (all 144 contests, Brier, lower is better)**

| Scale | 300 | 400 | 500 | 600 | 700 | 800 | 1000 |
|---|---|---|---|---|---|---|---|
| Brier | 0.1864 | 0.1800 | 0.1764 | 0.1746 | 0.1740 | 0.1741 | 0.1757 |

The curve is flat between 600 and 800.

**By contest type (best scale, Brier at 400 -> at best)**

| Type | Contests | Best scale | At 400 | At best |
|---|---|---|---|---|
| Div. 2 | 89 | 800 | 0.1819 | 0.1752 |
| Div. 1 | 27 | 600 | 0.1959 | 0.1910 |
| Div. 1 + Div. 2 | 23 | 800 | 0.1613 | 0.1548 |

**By rating gap (how often the higher-rated person finished higher)**

| Gap | Actual | Predicted @400 | Predicted @700 |
|---|---|---|---|
| 0-100 | 55.5% | 56.7% | 53.9% |
| 100-200 | 64.6% | 70.1% | 62.0% |
| 200-400 | 75.7% | 84.0% | 72.3% |
| 400-800 | 84.9% | 95.8% | 86.2% |
| 800+ | 86.6% | 99.7% | 97.0% |

## Limitations

- Div. 3, Div. 4 and Educational rounds are **not in the sample** (my filter used
  contest type `CF`, which excludes them).
- Pairs from the same contest share participants, so they are not independent;
  the true uncertainty is larger than 288,000 pairs suggests.
- I did not separate first-time participants, whose starting ratings are not real estimates.
- One time window, one time split. The tuned scale and cap may not carry over to other periods.
- The ideas about why favourites saturate at ~87% (underrated new accounts, bad days,
  noise that does not shrink with rating) are hypotheses I have not tested.

## What I would do next

Add the missing contest types, test first-timers separately, and replace the hard cap with
a smoother correction.

## Run it

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m pytest
```
Then open `02_calibration.ipynb`. The first run fetches ~150 contests at one request per
two seconds (about 5 minutes); responses are cached in `data/`.

## Structure

`cfeval/api.py` fetch and cache, `model.py` win probability, `pairs.py` test pairs,
`metrics.py` Brier and calibration, `contests.py` helpers, `tests/` unit tests.