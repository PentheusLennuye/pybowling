#!/usr/bin/env python
"""Pybowling Python pseudocode for other languages."""

import random

FRAME = 0
ROLL = 1


def main():  # pragma: no cover
    """Start here."""
    scorecard = get_scorecard()
    for frame in range(1, 10):
        fallen_pins = roll_ball(10)
        scorecard = score((frame, 1), fallen_pins, scorecard)
        if fallen_pins == 10:
            continue
        fallen_pins = roll_ball(10 - fallen_pins)
        scorecard = score((frame, 2), fallen_pins, scorecard)
        print(scorecard)

    # Final frame
    fallen_pins = 0
    for roll in range(1, 4):
        fallen_pins = roll_ball(10 - fallen_pins)
        scorecard = score((10, roll), fallen_pins, scorecard)
        if fallen_pins == 10:
            fallen_pins = 0  # reset
        print(scorecard)


def get_scorecard() -> list:
    """Return an empty scorecard ready in memory."""
    return [
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 0, 0],
    ]


def roll_ball(pins_remaining: int) -> int:
    """Return the number of pins that fell. This is a procedure."""
    return random.randint(0, pins_remaining)


def score(game_state: tuple, fallen_pins: int, scorecard: list) -> list:
    """Score according to the roll."""
    o_scorecard: list = scorecard.copy()
    roll: int = game_state[ROLL]
    frame: int = game_state[FRAME]
    if roll < 2:
        # Check previous frames for marks and finalize their running
        # score
        if frame > 1 and sum(scorecard[frame - 2][:2]) == 10:  # Marked
            if scorecard[frame - 2][0] != 10:  # The previous frame is a spare
                if frame > 2:
                    o_scorecard[frame - 2][-1] = scorecard[frame - 3][-1] + 10 + fallen_pins
                else:
                    o_scorecard[frame - 2][-1] = 10 + fallen_pins
                # The previous was a strike. Check if the the ante was a
                # strike
            else:
                if scorecard[frame - 3][0] == 10:  # The ante was a strike!
                    if frame > 3:
                        o_scorecard[frame - 3][-1] = scorecard[frame - 4][-1] + 20 + fallen_pins
                    else:
                        o_scorecard[frame - 3][-1] = 20 + fallen_pins

        o_scorecard[frame - 1][0] = fallen_pins
        return o_scorecard

    if roll < 3:
        o_scorecard[frame - 1][1] = fallen_pins

        # If the previous frame was a strike, add this frame's score to
        # the previous frame
        if frame > 1 and scorecard[frame - 2][0] == 10:
            if frame > 2:
                o_scorecard[frame - 2][-1] = sum(o_scorecard[frame - 1][:2]) + 10 + scorecard[frame - 3][-1]
            else:
                o_scorecard[frame - 2][-1] = sum(o_scorecard[frame - 1][:2]) + 10

        if sum(o_scorecard[frame - 1][:2]) == 10:  # Spare
            return o_scorecard

        # Open frame ───────────────────────────────────────────────────
        if frame > 1:
            o_scorecard[frame - 1][-1] = scorecard[frame - 2][-1] + sum(o_scorecard[frame - 1][:2])
            return o_scorecard

        # First frame does not have a cumulative score
        o_scorecard[0][-1] = sum(o_scorecard[0][:2])
        return o_scorecard

    # This the final frame, obviously
    o_scorecard[9][2] = fallen_pins
    o_scorecard[9][-1] = sum(o_scorecard[9][:3]) + scorecard[8][-1]
    return o_scorecard


if __name__ == "__main__":  # pragma: no cover
    main()
