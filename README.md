# Card Game AI Agents

**Course:** CSCI 630
**Project:** Card Game AI Agents
**Card game:** 4 player version of UNO

**Code:** https://github.com/Visuuuu/csci-630-2261-CardGame

## Introduction

A 4 player UNO style card game is developed. Various AI agent approaches are analysed in common game scenarios. The game, agents and analysis are decoupled from one another.
Agents include Random, Greedy, Heuristic (Rule-Based) and Monte Carlo V1. Monte Carlo V2 builds upon Monte Carlo V1 by incorporating knowledge of what an opponent may do during rollouts.
The project comprises:
- Python card game engine and AI agents
- A Tkinter desktop interface, which facilitates AI only and local human gameplay
- A browser interface built using React and Vite, communicating with a Python FastAPI backend
- AI only multi-agent games, head-to-head Monte Carlo V1/V2 matchups, simulation budget experimentation and ruleset testing
- CSV analysis files, PNG visualisations and collated research information
No external data or trained machine learning models are utilised. Agents utilise randomness, rule-based scoring and approximate simulation.

## Research

- How do the Random, Greedy, Heuristic and Monte Carlo agents fare in terms of game wins and average end-hand scores?
- What is the additional processing time incurred by more complex agents?
- Does raising the Monte Carlo simulation budget enhance agent performance?
- To what extent does Monte Carlo V2's enhanced understanding of opponent behaviour affect performance?
- How do results differ between the core 104 card and extended 108 card rulesets?

## Technology

- Python 3.10+
- Tkinter
- FastAPI and Uvicorn
- React, Vite and Node.js
- Matplotlib

## Initial Steps

### 1. Clone the project

```bash
git clone https://github.com/Visuuuu/csci-630-2261-CardGame.git
cd csci-630-2261-CardGame
```

### 2. Install Python

**macOS/Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

**Windows PowerShell:**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### 3. Execute browser interface (React and FastAPI)

Launch and maintain two terminal sessions at the project root.

**Terminal 1: Python backend**

```bash
source .venv/bin/activate
python -m uvicorn api.server:app --host 127.0.0.1 --port 8000
```

Access the backend API at: http://127.0.0.1:8000/docs

**Terminal 2: React frontend**

```bash
cd web
npm install   # needed the first time, or after dependency changes
npm run dev
```

Navigate to the local address provided by Vite (usually http://localhost:5173/). Node.js and npm must be installed. The backend and frontend must both be executed on the same computer for local interface use.
During AI only gameplay, an interface can show all players' hands to viewers. However, agents do not have access to opponents' hands. During human gameplay, players' hands are confidential.

### 4. Or execute the Tkinter desktop interface

With the Python environment activated, at the project root:

```bash
python -m interface.uno_gui
```

The interface allows strategy definition, AI auto-play and human card play. It also provides Wild colour choice, a gameplay history and agent analysis. Again, during local human gameplay, only the relevant player can see their own hand.
On some Linux systems, Tkinter may need to be separately installed. Confirm that it is available via:

```bash
python -m tkinter
```

## Gameplay

- 4 players, each dealt 7 cards
- Cards can be played if they match by colour, number or function. Wild cards allow colour designation.
- Skip, Reverse, Draw Two and Wild functionality is available.
- Draw and pass if unable to play any cards.
- An automatic 'UNO!' message is given if a player holds just one card.
- Players instantly win by playing their final card.
- Core ruleset: no Wild Draw Four cards are available.
- Extended ruleset: 4 Wild Draw Four cards are introduced. Players can only play these if they hold no cards of the current colour.
- Multi-card play, free-play, enforced UNO calling and Wild Draw Four challenges are beyond the project's scope. Wild Draw Four itself is implemented in the optional 108-card ruleset. As such, the project's ruleset is an abridged version and not a full UNO ruleset duplication.

## AI Agent Approaches

Agent | Approach
--- | ---
Random | Chooses randomly from permissible options
Greedy | Plays highest-scoring allowable card
Heuristic | Applies scoring based on card score, number of matching colour cards, function benefits and special Wild card treatment
Monte Carlo V1 | Analyses permissible options by conducting random rollouts and estimating future top card modifications
Monte Carlo V2 | Builds on Monte Carlo V1. Potential opposing hands are sampled and opponent play within rollouts is limited to valid options

Monte Carlo agents analyse possible options by undertaking multiple simulated future game scenarios. They then score and favour the option with the greatest mean benefit. Usually 25 rollouts are conducted per option and rollout depth is 3. Within rollouts, an agent continues its simulated gameplay using a Greedy policy.
Whilst Monte Carlo V2 improves opponent behaviour simulation, neither version of Monte Carlo models the full 4 player game and opponents' continuously confidential hands. Agents only have access to suitable information regarding their own hand and general game state.

## Final Analysis

The final analysis increased the scale of initial investigation analyses to 2,400 full games per analysis. With 4 unique agent approach combinations, there are 4! = 24 different seating plans. 100 iterations of each plan result in 2,400 games. Main analyses used the core 104 card ruleset, alongside a Monte Carlo simulation budget of 25 and rollout depth of 3.

Analysis | Details | Games
--- | --- | ---
Tournament A | Random, Greedy, Heuristic and Monte Carlo V1 agents | 2,400
Tournament B | Random, Greedy, Heuristic and Monte Carlo V2 agents | 2,400
Matched V1/V2 | 2,400 equivalent initial situations. One game was analysed for each agent version | 4,800
Simulation budget | 25, 50 and 100 rollouts per option. 2,400 games analysed for each | 7,200
Ruleset | Core (104 card) and extended (108 card) rulesets. 2,400 games analysed for each | 4,800
Total | Different analyses | 21,600

Furthermore, the same state analysis also analyses agent choices based on equivalent agent information. It is not an extra analysis beyond tournaments.

### Main analysis results - wins

Agent | Tournament A (V1 agents) | Tournament B (V2 agents)
--- | --- | ---
Random | 23.00% | 21.88%
Greedy | 23.17% | 22.33%
Heuristic | 29.04% | 28.58%
Monte Carlo | 24.79% (V1) | 27.21% (V2)

As indicated by the highest recorded win-rates, the Heuristic agent outperformed others in both main analyses. It also had the lowest mean end-hand scores (16.40 in tournament A and 16.36 in tournament B).

### Head-to-head Monte Carlo V1/V2 analysis

Parameter | V1 | V2
--- | --- | ---
Wins (of 2,400) | 639 | 673
Win rate | 26.62% | 28.04%
95% Wilson interval | 24.90-28.43% | 26.28-29.87%
Mean end-hand score | 19.26 | 19.75
Mean processing time | 1.5732ms | 2.1708ms

Although V2 had a 1.42 percentage-point higher observed win rate than V1, it incurred greater processing time. Of head-to-head matchups, 381 were exclusively V2 wins, 347 were solely V1 victories, 292 were co-victories and 1,380 were shared losses. Again, these observations do not definitively show that one agent is superior to another.

### Monte Carlo simulation budget analysis (V1)

Rollouts per option | Win rate | Mean end-hand score | Mean processing time
--- | --- | --- | ---
25 | 26.62% | 19.26 | 1.6142ms
50 | 26.00% | 18.82 | 3.1804ms
100 | 25.67% | 18.75 | 6.3642ms

Although end-hand scores improved slightly with a raised simulation budget, the observed win rate decreased slightly, from 26.62% to 25.67%. Moreover, processing time for a budget of 100 was roughly 3.94x greater than for a budget of 25.

### Ruleset analysis

Agent | Core (104 card) win rate | Extended (108 card) win rate
--- | --- | ---
Random | 23.33% | 22.46%
Greedy | 22.62% | 22.04%
Heuristic | 27.42% | 28.96%
Monte Carlo V1 | 26.62% | 26.54%

Wild Draw Four cards are available in the extended ruleset. All agents had higher mean remaining hand points within this ruleset, which is worse under this metric.

## Reproducing Analyses

Execute the following at the project root with the Python environment activated. CSV and chart files are pre-populated in the 'reports/' folder. Re-executing analyses will overwrite these. Prior to re-analysis, back-up existing findings if you wish to retain previously obtained results.

**Main analysis and same state analysis:**

```bash
python -m experiments.extended_ai_analysis --rounds 100 --mc-simulations 25 --mc-depth 3 --scenarios 12 --monte-carlo-version v1
python -m experiments.extended_ai_analysis --rounds 100 --mc-simulations 25 --mc-depth 3 --scenarios 12 --monte-carlo-version v2
```

**Head-to-head Monte Carlo V1/V2 analysis and charts:**

```bash
python -m experiments.compare_monte_carlo_versions
python -m experiments.plot_monte_carlo_versions
```

**Simulation budget analysis and charts:**

```bash
python -m experiments.monte_carlo_budget
python -m experiments.plot_monte_carlo_budget
```

**Ruleset analysis and collated analysis:**

```bash
python -m experiments.run_validation
python -m experiments.final_analysis
```

Currently, 2,400 games are analysed for each analysis type, as defined in the relevant main() function. Some ancillary scripts continue to default to the smaller scale of initial analyses. Therefore, the above commands should be used to reproduce final analysis reports.

**Optional systems verification:**

```bash
python -m experiments.system_check
```

## Report Structure

```text
reports/
├── extended_analysis/       # Main V1 tournament, charts, same-state CSV
├── extended_analysis_v2/    # Main V2 tournament, charts, same-state CSV
├── monte_carlo_versions/    # Matched V1/V2 comparison, CSVs, charts/
├── monte_carlo_budget/      # Budget comparison, CSVs, charts/
├── validation/              # 104-card / 108-card summary CSVs
└── final_analysis/          # Consolidated Markdown and JSON summaries
```

Summary and analysis information is retained within the repository to facilitate research interpretation and re-creation. Historic early report exports and local ZIP/ archive file back-ups are deliberately not included in the main report structure.

## Project Structure

```text
uno_game/     Cards, deck, rules, players, and game engine
agents/       AI strategy implementations and human-player representation
interface/    Tkinter GUI, controller, and demo features
api/          FastAPI backend for browser gameplay
web/          React/Vite browser frontend
experiments/  Tournaments, statistical summaries, reporting, and plotting
reports/      Final experiment CSVs, charts, and analysis
docs/         Architecture and experiment documentation (when present)
```

## Constraints

- The project is an abridged UNO style game and so does not implement all UNO rules.
- Monte Carlo rollouts model, but do not fully simulate, opponents' behaviour. Full 4 player game and opponents' continuously confidential hands are not modelled.
- Observed variations in win rates could be down to chance. Agent-specific confidence intervals do not independently demonstrate inter-agent significance.
- Processing times are machine and context dependent.
- Local, rather than remotely, pass-and-play is facilitated for human multi-player scenarios.

## Further Information

[Architecture and Game Rules](docs/ARCHITECTURE.md)
[Experimentation](docs/EXPERIMENTS.md)

## Repository

[GitHub repository](https://github.com/Visuuuu/csci-630-2261-CardGame)
