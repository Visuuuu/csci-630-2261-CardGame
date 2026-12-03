# Extended AI Experiment Summary

- Complete games attempted: **240**
- Unfinished at turn cap: **0**
- Seat balancing: all 24 assignments repeated **10** times
- Monte Carlo candidate simulations: **25**
- Rollout depth: **3**

| Strategy | Wins | Win rate | Avg hand points | Avg decision ms |
|---|---:|---:|---:|---:|
| Random | 62/240 | 25.83% | 24.37 | 0.0006 |
| Greedy | 46/240 | 19.17% | 16.77 | 0.0007 |
| Heuristic | 73/240 | 30.42% | 15.76 | 0.0019 |
| Monte Carlo V1 | 59/240 | 24.58% | 19.85 | 1.5870 |

Same-state scenarios: **12**.
Each agent received identical observed cards in each scenario.

Note: these measurements do not by themselves establish statistical significance.
