import pytest
from app import Figure


@pytest.mark.unit
def test_triangle_type():
    triangle = Figure("трикутник", 4)
    assert triangle.type == "трикутник"
    assert triangle.get_angles() == 180


@pytest.mark.unit
@pytest.mark.parametrize("figure_name", Figure.FIGURES)
def test_allowed_figure(figure_name: str):
    fig = Figure(figure_name, 1)
    assert fig.type == figure_name
    assert fig.get_figure_type() == figure_name


def test_square_with_length_ten(square: Figure):
    assert square.type == "квадрат"
    assert square.length == 10
    assert square.get_figure_length() == 10
    assert square.get_angles() == 360


@pytest.mark.parametrize("bad_type", ["коло", "ромб", "", None, 123])
def test_invalid_figure_type(bad_type):
    with pytest.raises((ValueError, TypeError)):
        Figure(bad_type, 5)


@pytest.mark.parametrize("bad_length", [0, -1, -10.5, "5", True, None])
def test_invalid_figure_length(bad_length):
    with pytest.raises((ValueError, TypeError)):
        Figure("квадрат", bad_length)


def test_module_fixture_usage(allowed_figures: tuple[str, ...]):
    assert "квадрат" in allowed_figures
    assert len(allowed_figures) == 3


def test_text_file_fixture(text_file):
    assert text_file.read_text(encoding="utf-8") == "готово"


def test_console_output(capsys):
    fig = Figure("трикутник", 3)
    print(f"{fig.type}:{fig.length}")
    captured = capsys.readouterr()
    assert captured.out.strip() == "трикутник:3"


def test_monkeypatch_attr(monkeypatch):
    fig = Figure("квадрат", 5)
    monkeypatch.setattr(fig, "length", 25)
    assert fig.get_figure_length() == 25