import pytest
from app import Figure


@pytest.fixture
def length() -> int:
    return 10


@pytest.fixture
def square(length: int) -> Figure:
    return Figure("квадрат", length)


@pytest.fixture(scope="module")
def allowed_figures() -> tuple[str, ...]:
    return Figure.FIGURES


@pytest.fixture
def text_file(tmp_path):
    path = tmp_path / "result.txt"
    path.write_text("готово", encoding="utf-8")
    yield path
    if path.exists():
        path.unlink()