class Figure:
    ANGLES_MAP = {
        "квадрат": 360,
        "прямокутник": 360,
        "трикутник": 180,
    }

    def __init__(self, figure_type: str, length: float):
        if figure_type not in self.ANGLES_MAP:
            raise ValueError(f"Невідомий тип фігури: {figure_type}")
        if isinstance(length, bool) or not isinstance(length, (int, float)):
            raise TypeError("Довжина має бути числом")
        if length <= 0:
            raise ValueError("Довжина має бути більшою за нуль")

        self.figure_type = figure_type
        self.length = length

    def get_figure_type(self) -> str:
        return self.figure_type

    def get_figure_length(self) -> float:
        return self.length

    def get_angles(self) -> int:
        return self.ANGLES_MAP[self.figure_type]


def main() -> None:  # pragma: no cover
    fig = Figure("квадрат", 5)
    print(fig.get_figure_type(), fig.get_figure_length(), fig.get_angles())


if __name__ == "__main__":  # pragma: no cover
    main()