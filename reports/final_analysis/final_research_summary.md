# Comparative AI Agents for a Strategic Card Game

## Final Experimental Results and Analysis

Generated from the project's existing CSV reports.

### 1. Four-agent comparison by ruleset

#### baseline_104

| Strategy | Wins | Win rate (%) | CI low (%) | CI high (%) | Avg hand points | Avg decision (ms) |
| --- | --- | --- | --- | --- | --- | --- |
| Random | 560 | 23.33 | 21.68 | 25.07 | 23.46 | 0.00 |
| Greedy | 543 | 22.62 | 21.00 | 24.34 | 17.34 | 0.00 |
| Heuristic | 658 | 27.42 | 25.67 | 29.24 | 16.49 | 0.00 |
| Monte Carlo | 639 | 26.62 | 24.90 | 28.43 | 19.26 | 1.59 |

#### extended_108

| Strategy | Wins | Win rate (%) | CI low (%) | CI high (%) | Avg hand points | Avg decision (ms) |
| --- | --- | --- | --- | --- | --- | --- |
| Random | 539 | 22.46 | 20.83 | 24.17 | 32.12 | 0.00 |
| Greedy | 529 | 22.04 | 20.43 | 23.74 | 24.89 | 0.00 |
| Heuristic | 695 | 28.96 | 27.18 | 30.81 | 24.24 | 0.00 |
| Monte Carlo | 637 | 26.54 | 24.81 | 28.34 | 25.49 | 1.97 |

Results from the two rulesets are shown separately because the legal card set differs.

### 2. Monte Carlo simulation budget

| Simulations | Wins | Win rate (%) | Avg points | Avg decision (ms) |
| --- | --- | --- | --- | --- |
| 25 | 639 | 26.62 | 19.26 | 1.61 |
| 50 | 624 | 26.00 | 18.82 | 3.18 |
| 100 | 616 | 25.67 | 18.75 | 6.36 |

Highest observed win-rate budget: **25**.

Lowest observed decision-time budget: **25**.

These are descriptive rankings, not proof that a particular simulation budget is optimal.

### 3. Monte Carlo V1 versus V2

| Version | Wins | Win rate (%) | CI low (%) | CI high (%) | Avg points | Avg decision (ms) |
| --- | --- | --- | --- | --- | --- | --- |
| V1 | 639 | 26.62 | 24.90 | 28.43 | 19.26 | 1.57 |
| V2 | 673 | 28.04 | 26.28 | 29.87 | 19.75 | 2.17 |

Observed V2 minus V1 differences:

- Win rate: +1.42 percentage points.
- Average remaining hand points: +0.48.
- Average decision time: +0.5976 ms.

#### Matched initial conditions

- Both versions won: 292
- Only V1 won: 347
- Only V2 won: 381
- Neither version won: 1380
- Total matched pairs: 2400

A negative remaining-points difference favors V2, while a positive decision-time difference means V2 required more computation.

### 4. Interpretation and limitations

1. The four primary AI strategies were Random, Greedy, Heuristic and Monte Carlo.
2. Win rate, remaining hand points and decision time are different performance dimensions; none alone establishes overall algorithm superiority.
3. The win-rate intervals are Wilson 95% intervals for individual observed rates. They are not confidence intervals for the difference between two strategies.
4. Matches using shared starting seeds can diverge after different agent decisions. Matched seeds control initial conditions, not entire trajectories.
5. Monte Carlo V1 uses approximate futures. V2 samples legal hypothetical opponent moves but does not model persistent full four-player hidden hands or all action-card effects.
6. Observed decision times depend on the computer and runtime conditions.
7. Small tournament samples limit the strength of statistical conclusions. Further independent tournament blocks would strengthen future research.

### 5. Supporting figures

- `reports/monte_carlo_budget/charts/`
- `reports/monte_carlo_versions/charts/`

The figures and tables should be reviewed together when preparing the final presentation.
