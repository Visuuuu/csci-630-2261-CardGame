"""Local-only API adapter for the existing UNO game controller.

Run from the repository root: uvicorn api.server:app --reload
This is a single-machine demo service, not an authenticated multiplayer server.
"""
from __future__ import annotations

from threading import Lock
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from interface.demo_config import create_demo_controller
from uno_game.card import Color

app = FastAPI(title="UNO AI Arena local API")
_lock = Lock()
_controller = None
_game_number = 0
_revealed_player_id = None


class NewGame(BaseModel):
    lineup: list[str]
    include_draw_four: bool = False


class Move(BaseModel):
    card_index: int | None = None
    chosen_color: str | None = None


def _require_game():
    if _controller is None:
        raise HTTPException(status_code=409, detail="Start a new game first")
    return _controller


def _card_json(card):
    typ = getattr(card.card_type, "value", str(card.card_type))
    color = getattr(card.color, "value", str(card.color))
    return {"color": color.title(), "kind": str(typ), "label": str(card), "short": str(card).replace("DRAW_TWO", "+2")}


def _state():
    controller = _require_game()
    game = controller.game
    current_id = game.current_player.player_id if not game.game_over else -1
    is_human = current_id >= 0 and controller.is_human_turn
    revealed = is_human and _revealed_player_id == current_id
    hand = list(game.current_player.hand) if revealed else []
    legal = game.get_current_legal_cards() if revealed else []
    # Public research demo only: never include opponent hands if any seat is Human.
    all_ai = all(not getattr(agent, "is_human", False) for agent in controller.agents)
    all_hands = (
        [{"player_id": p.player_id, "cards": [_card_json(c) for c in p.hand]}
         for p in game.players]
        if all_ai else []
    )
    # Membership by card value is intentional: duplicate cards are equally legal.
    return {
        "game_number": _game_number,
        "players": [{"id": p.player_id, "name": p.name,
                     "count": p.hand_size(),
                     "is_human": getattr(controller.agents[p.player_id], "is_human", False)}
                    for p in game.players],
        "current_player_id": current_id,
        "turn_count": game.turn_count,
        "top_card": _card_json(game.top_card),
        "active_color": getattr(game.active_color, "value", str(game.active_color)).title(),
        "deck_count": len(game.deck.draw_pile) if hasattr(game.deck, "draw_pile") else None,
        "game_over": game.game_over,
        "winner": game.winner.name if game.winner else None,
        "needs_reveal": is_human and not revealed,
        "all_ai": all_ai,
        "all_hands": all_hands,
        "hand": [_card_json(c) for c in hand],
        "legal_indices": [i for i, c in enumerate(hand) if c in legal],
        "history": [{"turn": r.turn_number, "message": r.message,
                     "player_id": r.player_id} for r in controller.turn_history[-18:]],
    }


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.get("/api/game")
def game_state():
    with _lock:
        return _state()


@app.post("/api/new")
def new_game(config: NewGame):
    global _controller, _game_number, _revealed_player_id
    with _lock:
        try:
            new_controller = create_demo_controller(
                agent_types=config.lineup,
                game_seed=42 + _game_number,
                mc_simulations=25,
                mc_depth=3,
                include_draw_four=config.include_draw_four,
            )
        except (ValueError, TypeError) as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        _controller = new_controller
        _game_number += 1
        _revealed_player_id = None
        return _state()


@app.post("/api/reveal")
def reveal():
    global _revealed_player_id
    with _lock:
        ctl = _require_game()
        if ctl.game.game_over or not ctl.is_human_turn:
            raise HTTPException(status_code=409, detail="Not a human turn")
        _revealed_player_id = ctl.game.current_player.player_id
        return _state()


@app.post("/api/play")
def play(move: Move):
    global _revealed_player_id
    with _lock:
        ctl = _require_game()
        if ctl.game.game_over or not ctl.is_human_turn:
            raise HTTPException(status_code=409, detail="Not a human turn")
        if _revealed_player_id != ctl.game.current_player.player_id:
            raise HTTPException(status_code=409, detail="Reveal your hand first")
        hand = list(ctl.game.current_player.hand)
        if move.card_index is None:
            card = None
        elif 0 <= move.card_index < len(hand):
            card = hand[move.card_index]
        else:
            raise HTTPException(status_code=400, detail="Invalid card index")
        chosen_color = None
        if move.chosen_color is not None:
            try:
                chosen_color = next(c for c in Color if c.value.lower() == move.chosen_color.lower())
            except StopIteration:
                raise HTTPException(status_code=400, detail="Invalid chosen color")
        try:
            ctl.submit_human_turn(card=card, chosen_color=chosen_color)
        except (ValueError, TypeError) as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        _revealed_player_id = None
        return _state()


@app.post("/api/step")
def ai_step():
    global _revealed_player_id
    with _lock:
        ctl = _require_game()
        if ctl.game.game_over or ctl.is_human_turn:
            raise HTTPException(status_code=409, detail="Waiting for a human or game finished")
        try:
            ctl.step()
        except (ValueError, TypeError) as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        _revealed_player_id = None
        return _state()
