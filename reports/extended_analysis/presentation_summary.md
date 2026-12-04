# Extended AI Experiment Summary — V1

- Complete games attempted: **2400**
- Unfinished at turn cap: **0**
- Seat balancing: all 24 assignments repeated **100** times
- Monte Carlo candidate simulations: **25**
- Rollout depth: **3**

| Strategy | Wins | Win rate | Avg hand points | Avg decision ms |
|---|---:|---:|---:|---:|
| Random | 552/2400 | 23.00% | 23.77 | 0.0006 |
| Greedy | 556/2400 | 23.17% | 17.15 | 0.0007 |
| Heuristic | 697/2400 | 29.04% | 16.40 | 0.0018 |
| Monte Carlo V1 | 595/2400 | 24.79% | 19.33 | 1.5463 |

Same-state scenarios: **12**.
Each agent received identical observed cards in each scenario.

Note: these measurements do not by themselves establish statistical significance.
