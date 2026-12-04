# Extended AI Experiment Summary — V2

- Complete games attempted: **2400**
- Unfinished at turn cap: **0**
- Seat balancing: all 24 assignments repeated **100** times
- Monte Carlo candidate simulations: **25**
- Rollout depth: **3**

| Strategy | Wins | Win rate | Avg hand points | Avg decision ms |
|---|---:|---:|---:|---:|
| Random | 525/2400 | 21.88% | 24.46 | 0.0006 |
| Greedy | 536/2400 | 22.33% | 17.72 | 0.0007 |
| Heuristic | 686/2400 | 28.58% | 16.36 | 0.0018 |
| Monte Carlo V2 | 653/2400 | 27.21% | 19.82 | 2.1645 |

Same-state scenarios: **12**.
Each agent received identical observed cards in each scenario.

Note: these measurements do not by themselves establish statistical significance.
