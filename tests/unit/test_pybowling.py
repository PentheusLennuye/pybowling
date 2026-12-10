"""Unit testing for pybowling executable."""

from pybowling import pybowling


def test_scorecard():
    """
    Ensure a scorecard has the correct number of frames and rolls.

    Each frame has two or three rolls. The last field is the cumulative
    score.
    """

    scorecard: list = pybowling.get_scorecard()
    assert 10 == len(scorecard)
    for i in range(9):
        assert isinstance(scorecard[i], list) and 3 == len(scorecard[i])
    assert isinstance(scorecard[9], list) and 4 == len(scorecard[9])


def test_roll_ball():
    """Ensure that rolling the ball returns an integer."""
    assert isinstance(pybowling.roll_ball((1, 1), 10, pybowling.get_scorecard()), int)


def test_score_initial_open_frame():
    """An open frame has neither strike nor spare."""

    scorecard = pybowling.get_scorecard()
    scorecard = pybowling.score((1, 1), 5, scorecard)
    scorecard = pybowling.score((1, 2), 4, scorecard)

    assert scorecard[0:2] == [[5, 4, 9], [0, 0, 0]]


def test_score_mid_game_open_frame():
    """An open frame has neither strike nor spare."""

    scorecard = pybowling.get_scorecard()
    scorecard = pybowling.score((1, 1), 5, scorecard)
    scorecard = pybowling.score((1, 2), 4, scorecard)
    scorecard = pybowling.score((2, 1), 5, scorecard)
    scorecard = pybowling.score((2, 2), 4, scorecard)

    assert scorecard[0:2] == [[5, 4, 9], [5, 4, 18]]


def test_score_spare_frame():
    """
    A frame with a spare returns no score as it is deferred for one
    roll.
    """

    scorecard = pybowling.get_scorecard()
    scorecard = pybowling.score((1, 1), 4, scorecard)
    scorecard = pybowling.score((1, 2), 6, scorecard)

    assert scorecard[0:2] == [[4, 6, 0], [0, 0, 0]]


def test_score_previous_spare_frame():
    """
    Add the first roll to a previous frame's total if it was a spare.
    """

    # Spare on first frame
    scorecard = pybowling.get_scorecard()
    scorecard = pybowling.score((1, 1), 4, scorecard)
    scorecard = pybowling.score((1, 2), 6, scorecard)  # Spare!
    scorecard = pybowling.score((2, 1), 3, scorecard)
    scorecard = pybowling.score((2, 2), 5, scorecard)

    assert scorecard[0:2] == [[4, 6, 13], [3, 5, 21]]

    # Spare on second frame
    scorecard = pybowling.get_scorecard()
    scorecard = pybowling.score((1, 1), 3, scorecard)
    scorecard = pybowling.score((1, 2), 5, scorecard)  # Spare!
    scorecard = pybowling.score((2, 1), 4, scorecard)
    scorecard = pybowling.score((2, 2), 6, scorecard)
    scorecard = pybowling.score((3, 1), 6, scorecard)

    assert scorecard[0:2] == [[3, 5, 8], [4, 6, 24]]


def test_score_strike_frame():
    """
    A frame with a strike returns no score as it is deferred for two
    rolls.
    """

    scorecard = pybowling.get_scorecard()
    scorecard = pybowling.score((1, 1), 10, scorecard)

    assert scorecard[0:2] == [[10, 0, 0], [0, 0, 0]]


def test_score_first_roll_two_strikes_ago():
    """
    On the first roll, if the previous two frames were both strikes,
    finalize the score from two previous frames.
    """
    # From first frame
    scorecard = pybowling.get_scorecard()
    scorecard = pybowling.score((1, 1), 10, scorecard)
    scorecard = pybowling.score((2, 1), 10, scorecard)
    scorecard = pybowling.score((3, 1), 5, scorecard)
    assert scorecard[0:1] == [
        [10, 0, 25],
    ]

    # From the second frame, accumulated score
    scorecard = pybowling.get_scorecard()
    scorecard = pybowling.score((1, 1), 5, scorecard)
    scorecard = pybowling.score((1, 2), 4, scorecard)
    scorecard = pybowling.score((2, 1), 10, scorecard)
    scorecard = pybowling.score((3, 1), 10, scorecard)
    scorecard = pybowling.score((4, 1), 5, scorecard)
    assert scorecard[0:3] == [[5, 4, 9], [10, 0, 34], [10, 0, 0]]


def test_score_second_roll_previous_strike_frame():
    """
    On the second roll, if the previous frame was a strike, finalize
    the score from first and second roll.
    """
    # From the first frame
    scorecard = pybowling.get_scorecard()
    scorecard = pybowling.score((1, 1), 10, scorecard)
    scorecard = pybowling.score((2, 1), 5, scorecard)
    scorecard = pybowling.score((2, 2), 4, scorecard)
    assert scorecard[0:2] == [[10, 0, 19], [5, 4, 28]]

    scorecard = pybowling.get_scorecard()
    scorecard = pybowling.score((1, 1), 5, scorecard)
    scorecard = pybowling.score((1, 2), 4, scorecard)
    scorecard = pybowling.score((2, 1), 10, scorecard)
    scorecard = pybowling.score((3, 1), 5, scorecard)
    scorecard = pybowling.score((3, 2), 4, scorecard)
    assert scorecard[0:3] == [[5, 4, 9], [10, 0, 28], [5, 4, 37]]


def test_score_double_strike_final_frame():
    """The final frame, if marked, gets a third roll."""
    scorecard = [
        [5, 4, 9],
        [5, 4, 18],
        [5, 4, 27],
        [5, 4, 36],
        [5, 4, 45],
        [5, 4, 54],
        [5, 4, 63],
        [5, 4, 72],
        [5, 4, 81],
        [10, 5, 0, 0],
    ]
    scorecard = pybowling.score((10, 3), 4, scorecard)
    assert scorecard[9] == [10, 5, 4, 100]
