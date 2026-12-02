import unittest
from unittest.mock import patch
from app import Figure, ask_length_from_user


class TestFigure(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.default_length = 10

    @classmethod
    def tearDownClass(cls):
        cls.default_length = None

    def setUp(self):
        self.square = Figure("квадрат", self.default_length)

    def tearDown(self):
        del self.square

    def test_get_figure_type_and_length(self):
        self.assertEqual(self.square.get_figure_type(), "квадрат")
        self.assertEqual(self.square.get_figure_length(), 10)

    def test_get_angles_for_all_types(self):
        self.assertEqual(Figure("квадрат", 5).get_angles(), 360)
        self.assertEqual(Figure("прямокутник", 6).get_angles(), 360)
        self.assertEqual(Figure("трикутник", 4).get_angles(), 180)

    def test_invalid_zero_length(self):
        with self.assertRaises(ValueError):
            Figure("квадрат", 0)

    def test_invalid_negative_length(self):
        with self.assertRaises(ValueError):
            Figure("трикутник", -3)

    def test_unknown_figure_type(self):
        with self.assertRaises(ValueError):
            Figure("коло", 5)

    def test_subtest_figure_types_and_angles(self):
        cases = [
            ("квадрат", 2, "квадрат", 2, 360),
            ("прямокутник", 8, "прямокутник", 8, 360),
            ("трикутник", 5, "трикутник", 5, 180),
        ]
        for f_type, length, expected_type, expected_length, expected_angles in cases:
            with self.subTest(figure_type=f_type, length=length):
                fig = Figure(f_type, length)
                self.assertEqual(fig.get_figure_type(), expected_type)
                self.assertEqual(fig.get_figure_length(), expected_length)
                self.assertEqual(fig.get_angles(), expected_angles)

    @patch("builtins.input", return_value="12.5")
    def test_ask_length_from_user_valid(self, mock_input):
        result = ask_length_from_user()
        self.assertEqual(result, 12.5)
        mock_input.assert_called_once_with("Введіть довжину фігури: ")

    @patch("builtins.input", return_value="-2")
    def test_ask_length_from_user_invalid(self, mock_input):
        with self.assertRaises(ValueError):
            ask_length_from_user()
        mock_input.assert_called_once_with("Введіть довжину фігури: ")


if __name__ == "__main__":
    unittest.main()