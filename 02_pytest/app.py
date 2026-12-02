class Figure:
    FIGURES = ("квадрат", "прямокутник", "трикутник")
    ANGLES_SUM = {
        "квадрат": 360,
        "прямокутник": 360,
        "трикутник": 180,
    }

    def __init__(self, figure_type: str, length: float):
        if figure_type not in self.FIGURES:
            raise ValueError(f"Недопустимий тип фігури: {figure_type}")
        if isinstance(length, bool) or not isinstance(length, (int, float)):
            raise TypeError("Довжина має бути числом")
        if length <= 0:
            raise ValueError("Довжина має бути більшою за нуль")

        self.type = figure_type
        self.length = length

    def get_figure_type(self) -> str:
        return self.type

    def get_figure_length(self) -> float:
        return self.length

    def get_angles(self) -> int:
        return self.ANGLES_SUM[self.type]