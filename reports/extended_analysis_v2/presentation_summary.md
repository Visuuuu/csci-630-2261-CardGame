# Extended AI Experiment Summary — V2

- Complete games attempted: **240**
- Unfinished at turn cap: **0**
- Seat balancing: all 24 assignments repeated **10** times
- Monte Carlo candidate simulations: **25**
- Rollout depth: **3**

| Strategy | Wins | Win rate | Avg hand points | Avg decision ms |
|---|---:|---:|---:|---:|
| Random | 52/240 | 21.67% | 25.61 | 0.0006 |
| Greedy | 56/240 | 23.33% | 17.51 | 0.0007 |
| Heuristic | 65/240 | 27.08% | 18.50 | 0.0020 |
| Monte Carlo V2 | 67/240 | 27.92% | 21.90 | 2.2452 |

Same-state scenarios: **12**.
Each agent received identical observed cards in each scenario.

Note: these measurements do not by themselves establish statistical significance.
