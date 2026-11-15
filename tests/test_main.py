import io
import getpass
import unittest
import warnings
from contextlib import redirect_stdout
from unittest.mock import patch

from main import format_assessment, main
from password_checker import PasswordAssessment


class FormatAssessmentTests(unittest.TestCase):
    def test_format_assessment_shows_score_rating_and_recommendations(self):
        assessment = PasswordAssessment(
            score=2,
            rating="Слабый",
            missing_requirements=(
                "Добавьте прописную букву.",
                "Добавьте цифру.",
                "Добавьте специальный символ.",
            ),
        )

        result = format_assessment(assessment)

        self.assertEqual(
            result,
            "Оценка: Слабый (2/5)\n"
            "Рекомендации:\n"
            "- Добавьте прописную букву.\n"
            "- Добавьте цифру.\n"
            "- Добавьте специальный символ.",
        )

    def test_format_assessment_congratulates_when_nothing_is_missing(self):
        assessment = PasswordAssessment(
            score=5,
            rating="Сильный",
            missing_requirements=(),
        )

        result = format_assessment(assessment)

        self.assertEqual(
            result,
            "Оценка: Сильный (5/5)\nВсе требования выполнены.",
        )


class MainTests(unittest.TestCase):
    @patch("main.getpass.getpass", return_value="Secret1!")
    def test_main_uses_getpass_and_never_prints_the_password(self, mock_getpass):
        output = io.StringIO()

        with redirect_stdout(output):
            main()

        mock_getpass.assert_called_once_with("Введите пароль: ")
        self.assertNotIn("Secret1!", output.getvalue())
        self.assertIn("Оценка: Сильный (5/5)", output.getvalue())

    def test_main_aborts_before_unsafe_getpass_fallback(self):
        fallback_read_started = False

        def unsafe_getpass(_prompt):
            nonlocal fallback_read_started
            warnings.warn("Ввод может отображаться.", getpass.GetPassWarning)
            fallback_read_started = True
            return "VisibleSecret1!"

        output = io.StringIO()

        with patch("main.getpass.getpass", side_effect=unsafe_getpass):
            with redirect_stdout(output):
                main()

        self.assertFalse(fallback_read_started)
        self.assertNotIn("Оценка:", output.getvalue())
        self.assertIn("Не удалось безопасно скрыть ввод пароля.", output.getvalue())


if __name__ == "__main__":
    unittest.main()
