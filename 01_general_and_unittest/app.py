class Figure:
    ANGLES_SUM = {
        "квадрат": 360,
        "прямокутник": 360,
        "трикутник": 180,
    }

    def __init__(self, figure_type: str, length: float):
        if figure_type not in self.ANGLES_SUM:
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
        return self.ANGLES_SUM[self.figure_type]


def ask_length_from_user() -> float:
    raw_value = input("Введіть довжину фігури: ")
    length = float(raw_value)
    if length <= 0:
        raise ValueError("Довжина має бути більшою за нуль")
    return length


if __name__ == "__main__":
    sq = Figure("квадрат", 5)
    rect = Figure("прямокутник", 4)
    tri = Figure("трикутник", 3)

    for fig in (sq, rect, tri):
        print(
            f"Тип: {fig.get_figure_type()}, "
            f"Довжина: {fig.get_figure_length()}, "
            f"Сума кутів: {fig.get_angles()}"
        )