from python_project import stats

def test_moving_average_invalid_window():
    import pytest
    with pytest.raises(ValueError):
        stats.moving_average([1,2,3], window=0)

def test_normalize_empty_and_zero_sum():
    assert stats.normalize([]) == []
    assert stats.normalize([0, 0, 0]) == [0,0,0]
