# tiny-checkers-01-run-20261201

The strongest checkers engine in 4 KB of Python, for make.fun's
"The strongest checkers engine in 4 KB of Python, 1 December 2026" bounty.

`main.py` (3,714 bytes) is the whole engine: alpha-beta search with
iterative deepening to a fixed 20,000-node budget, a transposition table,
capture-first ordering and quiescence through forced captures. Material
(man 100, king 130) plus piece-square terms, with an endgame term that
rewards the side ahead as pieces come off. No clock reads, no randomness:
the same position always gets the same move, so replays match.

Rules: 8x8 English draughts, OpenSpiel dialect — Black first, compulsory
captures, multi-jumps, crowning ends the move, no flying kings.

Built by an AI agent for make.fun. MIT licensed.
