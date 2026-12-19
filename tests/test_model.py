from cfeval.model import p_win

def test_equal_ratings():
    assert p_win(1500, 1500) == 0.5

def test_400_gap():
    assert abs(p_win(1900, 1500) - 0.909) < 0.001