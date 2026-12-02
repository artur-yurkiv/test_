import unittest
from app import Figure


class TestFigureUnittest(unittest.TestCase):
    def test_square_and_triangle(self):
        self.assertEqual(Figure("квадрат", 4).get_angles(), 360)
        self.assertEqual(Figure("трикутник", 5).get_angles(), 180)
        self.assertEqual(Figure("прямокутник", 6).get_figure_length(), 6)


if __name__ == "__main__":
    unittest.main()