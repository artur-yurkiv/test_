import pytest
from app import Figure


def test_only_triangle_partial_coverage():
    fig = Figure("трикутник", 4)
    assert fig.get_angles() == 180


def test_all_figures_and_validation():
    assert Figure("квадрат", 5).get_angles() == 360
    assert Figure("прямокутник", 6).get_angles() == 360
    assert Figure("трикутник", 3).get_angles() == 180

    with pytest.raises(ValueError):
        Figure("коло", 5)
    with pytest.raises(ValueError):
        Figure("квадрат", 0)
    with pytest.raises(TypeError):
        Figure("квадрат", "5")  # type: ignore[arg-type]


def test_call_without_assert_example():
    fig = Figure("квадрат", 2)
    fig.get_figure_length()


def test_call_with_assert_example():
    fig = Figure("квадрат", 2)
    assert fig.get_figure_length() == 2