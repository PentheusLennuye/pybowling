#!/usr/bin/env python
"""Pybowling Python pseudocode for other languages."""

import random

FRAME = 0
ROLL = 1


def main():  # pragma: no cover
    """Start here."""
    scorecard = get_scorecard()

    # Frames 1 to 9
    for frame in range(1, 10):
        fallen_pins = roll_ball((frame, 1), 10, scorecard)
        if fallen_pins == 10:  # Strike, no second roll in this frame
            continue
        roll_ball((frame, 2), 10 - fallen_pins, scorecard)

    # Final frame
    fallen_pins = roll_ball((10, 1), 10, scorecard)
    frame_score: int = fallen_pins  # To decide on a bonus roll
    if fallen_pins == 10:
        fallen_pins = 0  # Reset the pins

    fallen_pins = roll_ball((10, 2), 10 - fallen_pins, scorecard)
    frame_score += fallen_pins

    if frame_score >= 10:  # Marked frame means a bonus roll
        if fallen_pins == 10:
            fallen_pins = 0  # Reset the pins
        fallen_pins = roll_ball((10, 3), 10 - fallen_pins, scorecard)


# Procedures, i.e. not functions ───────────────────────────────────────


def roll_ball(turn: tuple, pins_remaining: int, scorecard: list) -> int:
    """Return the number of pins that fell. This is a procedure."""
    fallen_pins: int = random.randint(0, pins_remaining)
    scorecard = score(turn, fallen_pins, scorecard)
    print(scorecard)
    return fallen_pins


# Functions ────────────────────────────────────────────────────────────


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


def score(game_state: tuple, fallen_pins: int, scorecard: list) -> list:
    """Score according to the roll."""
    roll: int = game_state[ROLL]
    frame: int = game_state[FRAME]

    return (lambda x, y, z: z, roll_one, roll_two, roll_three)[roll](frame, fallen_pins, scorecard)


def roll_one(frame: int, fallen_pins: int, scorecard: list) -> list:
    """
    Write down the pins knocked down, check for previous marked frames.
    """
    o_scorecard: list = scorecard.copy()
    if frame > 1 and sum(scorecard[frame - 2][:2]) == 10:  # Marked
        o_scorecard = finalize_previous_marks(frame, fallen_pins, scorecard)

    o_scorecard[frame - 1][0] = fallen_pins
    return o_scorecard


def finalize_previous_marks(frame: int, fallen_pins: int, scorecard: list) -> list:
    """
    Check previous frames for marks and finalize their running score.
    """
    if scorecard[frame - 2][0] != 10:  # The previous frame is a spare
        return finalize_spare(frame - 2, fallen_pins, scorecard)

    # The previous was a strike. Score two frames previous if it was
    # also a strike
    if scorecard[frame - 3][0] == 10:  # The ante was a strike!
        return finalize_two_strikes_ago(frame - 3, fallen_pins, scorecard)

    return scorecard.copy()


def finalize_spare(frame: int, fallen_pins: int, scorecard: list) -> list:
    """Add the roll to the previous spare."""
    o_scorecard: list = scorecard.copy()
    if frame > 0:
        o_scorecard[frame][-1] = scorecard[frame - 1][-1] + 10 + fallen_pins
        return o_scorecard

    o_scorecard[frame][-1] = 10 + fallen_pins
    return o_scorecard


def finalize_two_strikes_ago(frame: int, fallen_pins: int, scorecard: list) -> list:
    """
    Two strikes in a row means the first strike has at least twenty
    points.
    """
    o_scorecard: list = scorecard.copy()
    if frame > 0:
        o_scorecard[frame][-1] = scorecard[frame - 1][-1] + 20 + fallen_pins
        return o_scorecard

    o_scorecard[frame][-1] = 20 + fallen_pins
    return o_scorecard


def roll_two(frame: int, fallen_pins: int, scorecard: list) -> list:
    """
    Write down the pins knocked down, check for previous strike.
    """
    o_scorecard: list = scorecard.copy()
    o_scorecard[frame - 1][1] = fallen_pins
    if frame > 1 and scorecard[frame - 2][0] == 10:
        add_frame_score_to_previous_strike(frame, o_scorecard)

    # A spare in this frame means do not finalize
    if sum(o_scorecard[frame - 1][:2]) == 10:  # Spare
        return o_scorecard

    if frame == 1:  # No accumulated score yet
        o_scorecard[0][-1] = sum(o_scorecard[0][:2])
        return o_scorecard
    o_scorecard[frame - 1][-1] = scorecard[frame - 2][-1] + sum(o_scorecard[frame - 1][:2])
    return o_scorecard


def add_frame_score_to_previous_strike(frame: int, scorecard: list):
    """
    Since the previous frame was a strike, add this frame's score to
    the previous frame.
    """
    o_scorecard: list = scorecard.copy()
    if frame > 2:
        o_scorecard[frame - 2][-1] = sum(o_scorecard[frame - 1][:2]) + 10 + scorecard[frame - 3][-1]
    else:
        o_scorecard[frame - 2][-1] = sum(o_scorecard[frame - 1][:2]) + 10


def roll_three(frame: int, fallen_pins: int, scorecard: list) -> list:
    """
    A third roll is granted on the final frame.
    """
    o_scorecard: list = scorecard.copy()
    o_scorecard[9][2] = fallen_pins
    o_scorecard[9][-1] = sum(o_scorecard[9][:3]) + scorecard[8][-1]
    return o_scorecard


if __name__ == "__main__":  # pragma: no cover
    main()
