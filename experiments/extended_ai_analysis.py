"""Additional CSCI 630 analysis: balanced tournaments and same-state decisions.

Run from the repository root:
    python -m experiments.extended_ai_analysis --rounds 10

Requires the project's existing uno_game/, agents/, interface/ packages.
"""

import argparse
import csv
from itertools import permutations
from pathlib import Path
from statistics import mean
from time import perf_counter

from agents.base_agent import AgentObservation
from agents.greedy_agent import GreedyAgent
from agents.heuristic_agent import HeuristicAgent
from agents.monte_carlo_agent import MonteCarloAgent
from agents.monte_carlo_v2_agent import MonteCarloV2Agent
from agents.random_agent import RandomAgent
from interface.game_controller import GameController


BASE_STRATEGIES = ("Random", "Greedy", "Heuristic")


def strategies_for(version):
    return (*BASE_STRATEGIES, f"Monte Carlo {version.upper()}")


def make_agent(strategy, seed, simulations, depth):
    if strategy == "Random":
        return RandomAgent(seed=seed)
    if strategy == "Greedy":
        return GreedyAgent()
    if strategy == "Heuristic":
        return HeuristicAgent()
    if strategy == "Monte Carlo V1":
        return MonteCarloAgent(
            num_simulations=simulations,
            rollout_depth=depth,
            seed=seed,
        )
    if strategy == "Monte Carlo V2":
        return MonteCarloV2Agent(
            num_simulations=simulations,
            rollout_depth=depth,
            seed=seed,
        )
    raise ValueError(f"Unknown strategy: {strategy}")


def write_csv(path, rows, columns):
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def run_tournament(rounds, simulations, depth, max_turns, folder, strategies):
    """24 seat permutations per round, with deterministic per-game seeds."""
    records = []
    orderings = list(permutations(strategies))
    total = rounds * len(orderings)
    print(f"Running {total} games ({rounds} × 24 seat arrangements)...", flush=True)

    for round_number in range(rounds):
        for arrangement_index, lineup in enumerate(orderings):
            game_index = round_number * 24 + arrangement_index
            game_seed = 1000 + round_number  # paired seed within round
            names = [f"P{seat} - {strategy}" for seat, strategy in enumerate(lineup)]
            agents = [
                make_agent(strategy, 50000 + game_index * 4 + seat, simulations, depth)
                for seat, strategy in enumerate(lineup)
            ]
            controller = GameController(
                agents=agents,
                player_names=names,
                seed=game_seed,
            )
            result = controller.run_game(max_turns=max_turns, verbose=False)
            winner = result["winner"]
            for seat, strategy in enumerate(lineup):
                name = names[seat]
                times = result["decision_times_ms"][name]
                records.append({
                    "game": game_index + 1,
                    "round": round_number + 1,
                    "seat": seat,
                    "strategy": strategy,
                    "completed": int(bool(result["completed"])),
                    "win": int(winner == name),
                    "remaining_points": result["hand_points"][name],
                    "decision_count": len(times),
                    "decision_time_total_ms": round(sum(times), 6),
                    "turns_in_game": result["total_turns"],
                })
            if (game_index + 1) % 24 == 0:
                print(f"  Completed {game_index + 1}/{total} games", flush=True)

    write_csv(folder / "tournament_games.csv", records, [
        "game", "round", "seat", "strategy", "completed", "win",
        "remaining_points", "decision_count", "decision_time_total_ms",
        "turns_in_game",
    ])

    summary = []
    for strategy in strategies:
        items = [row for row in records if row["strategy"] == strategy]
        decisions = sum(row["decision_count"] for row in items)
        total_time = sum(row["decision_time_total_ms"] for row in items)
        wins = sum(row["win"] for row in items)
        summary.append({
            "strategy": strategy,
            "appearances": len(items),
            "wins": wins,
            "win_rate_percent": round(100 * wins / len(items), 2),
            "avg_remaining_points": round(mean(row["remaining_points"] for row in items), 2),
            "avg_decision_ms": round(total_time / decisions, 4) if decisions else 0,
            "total_decisions": decisions,
        })

    write_csv(folder / "tournament_summary.csv", summary, [
        "strategy", "appearances", "wins", "win_rate_percent",
        "avg_remaining_points", "avg_decision_ms", "total_decisions",
    ])
    print("\nTOURNAMENT RESULTS")
    for row in summary:
        print(f"{row['strategy']:15} wins {row['wins']:3}/{row['appearances']:3} "
              f"({row['win_rate_percent']:6.2f}%) | points {row['avg_remaining_points']:6.2f} "
              f"| decision {row['avg_decision_ms']:.4f} ms")
    return summary, records


def run_same_state_comparison(scenarios, simulations, depth, folder, strategies):
    """Give all strategies the exact same private observation per scenario."""
    comparisons = []
    found = 0
    trial = 0
    while found < scenarios and trial < max(500, scenarios * 100):
        # Sample a real initial hand and top discard; do not alter any live match.
        controller = GameController(
            agents=[RandomAgent(seed=trial * 10 + seat) for seat in range(4)],
            player_names=[f"P{seat}" for seat in range(4)],
            seed=20000 + trial,
        )
        game = controller.game
        hand = game.current_player.hand
        legal = tuple(game.get_current_legal_cards())
        trial += 1
        if len(set(legal)) < 2:
            continue  # We need an actual choice to compare strategies.

        observation = AgentObservation(
            hand=hand,
            legal_cards=legal,
            top_card=game.top_card,
            active_color=game.active_color,
        )
        found += 1
        for strategy_idx, strategy in enumerate(strategies):
            agent = make_agent(
                strategy,
                seed=70000 + found * 10 + strategy_idx,
                simulations=simulations,
                depth=depth,
            )
            start = perf_counter()
            decision = agent.choose_action(observation)
            elapsed = (perf_counter() - start) * 1000
            if decision.card not in legal:
                raise AssertionError(f"{strategy} returned an illegal card")
            comparisons.append({
                "scenario": found,
                "top_card": str(game.top_card),
                "active_color": game.active_color.value,
                "hand": " | ".join(str(card) for card in hand),
                "legal_cards": " | ".join(str(card) for card in legal),
                "strategy": strategy,
                "chosen_card": str(decision.card),
                "chosen_color": (
                    decision.chosen_color.value if decision.chosen_color else ""
                ),
                "decision_ms": round(elapsed, 4),
            })

    if found < scenarios:
        print(f"Note: found {found} usable scenarios instead of {scenarios}.")
    write_csv(folder / "same_state_decisions.csv", comparisons, [
        "scenario", "top_card", "active_color", "hand", "legal_cards",
        "strategy", "chosen_card", "chosen_color", "decision_ms",
    ])
    print(f"\nSAME-STATE COMPARISON: {found} scenarios; "
          f"{len(comparisons)} recorded agent decisions")
    for row in comparisons[:8]:
        print(f"  state {row['scenario']}: {row['strategy']} -> "
              f"{row['chosen_card']} {row['chosen_color']}")
    return comparisons


def make_charts(summary, folder):
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("Matplotlib not installed; CSV reports are still available.")
        return
    names = [row["strategy"].replace("Monte Carlo ", "MC ") for row in summary]
    metrics = [
        ("win_rate_percent", "Win rate (%)", "win_rates.png"),
        ("avg_remaining_points", "Avg remaining hand points", "remaining_points.png"),
        ("avg_decision_ms", "Avg decision time (ms)", "decision_times.png"),
    ]
    for key, label, filename in metrics:
        fig, ax = plt.subplots(figsize=(8, 4.5))
        ax.bar(names, [row[key] for row in summary])
        ax.set_ylabel(label)
        ax.set_title(f"Four-agent tournament: {label}")
        ax.tick_params(axis="x", labelrotation=10)
        fig.tight_layout()
        fig.savefig(folder / filename, dpi=180)
        plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=10,
                        help="24 complete games per round; 10 rounds = 240 games")
    parser.add_argument("--mc-simulations", type=int, default=25,
                        help="Monte Carlo futures per candidate move")
    parser.add_argument("--mc-depth", type=int, default=3)
    parser.add_argument("--max-turns", type=int, default=1000)
    parser.add_argument("--scenarios", type=int, default=12)
    parser.add_argument(
        "--monte-carlo-version", choices=("v1", "v2"), default="v1",
        help="Select which Monte Carlo agent occupies the fourth seat",
    )
    args = parser.parse_args()
    if min(args.rounds, args.mc_simulations, args.mc_depth, args.max_turns, args.scenarios) <= 0:
        parser.error("All numeric options must be positive")

    strategies = strategies_for(args.monte_carlo_version)
    # Keep the original V1 report directory and results untouched when running V2.
    folder = (Path("reports/extended_analysis") if args.monte_carlo_version == "v1"
              else Path("reports/extended_analysis_v2"))
    folder.mkdir(parents=True, exist_ok=True)
    summary, records = run_tournament(
        args.rounds, args.mc_simulations, args.mc_depth, args.max_turns, folder, strategies
    )
    comparisons = run_same_state_comparison(
        args.scenarios, args.mc_simulations, args.mc_depth, folder, strategies
    )
    make_charts(summary, folder)
    unfinished = sum(not bool(row["completed"]) for row in records) // 4
    report = [
        f"# Extended AI Experiment Summary — {args.monte_carlo_version.upper()}", "",
        f"- Complete games attempted: **{args.rounds * 24}**",
        f"- Unfinished at turn cap: **{unfinished}**",
        f"- Seat balancing: all 24 assignments repeated **{args.rounds}** times",
        f"- Monte Carlo candidate simulations: **{args.mc_simulations}**",
        f"- Rollout depth: **{args.mc_depth}**", "",
        "| Strategy | Wins | Win rate | Avg hand points | Avg decision ms |",
        "|---|---:|---:|---:|---:|",
    ]
    for item in summary:
        report.append(f"| {item['strategy']} | {item['wins']}/{item['appearances']} "
                      f"| {item['win_rate_percent']:.2f}% "
                      f"| {item['avg_remaining_points']:.2f} "
                      f"| {item['avg_decision_ms']:.4f} |")
    report.extend(["", f"Same-state scenarios: **{len(comparisons) // len(strategies)}**.",
                   "Each agent received identical observed cards in each scenario.", "",
                   "Note: these measurements do not by themselves establish statistical significance."])
    (folder / "presentation_summary.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"\nSaved reports under {folder}/")


if __name__ == "__main__":
    main()
