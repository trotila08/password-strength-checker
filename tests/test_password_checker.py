import unittest

from password_checker import PasswordAssessment, analyze_password


ALL_RECOMMENDATIONS = (
    "Используйте не менее 8 символов.",
    "Добавьте строчную букву.",
    "Добавьте прописную букву.",
    "Добавьте цифру.",
    "Добавьте специальный символ.",
)


class AnalyzePasswordTests(unittest.TestCase):
    def test_empty_password_is_weak_with_all_recommendations(self):
        assessment = analyze_password("")

        self.assertEqual(
            assessment,
            PasswordAssessment(
                score=0,
                rating="Слабый",
                missing_requirements=ALL_RECOMMENDATIONS,
            ),
        )

    def test_fully_compliant_password_is_strong(self):
        assessment = analyze_password("Strong1!")

        self.assertEqual(assessment.score, 5)
        self.assertEqual(assessment.rating, "Сильный")
        self.assertEqual(assessment.missing_requirements, ())

    def test_exactly_eight_characters_passes_length_rule(self):
        assessment = analyze_password("abcdefgh")

        self.assertEqual(assessment.score, 2)
        self.assertEqual(assessment.rating, "Слабый")
        self.assertNotIn(ALL_RECOMMENDATIONS[0], assessment.missing_requirements)

    def test_each_missing_character_type_has_its_recommendation(self):
        cases = (
            ("UPPER123!", "Добавьте строчную букву."),
            ("lower123!", "Добавьте прописную букву."),
            ("Strong!!", "Добавьте цифру."),
            ("Strong12", "Добавьте специальный символ."),
        )

        for password, expected_recommendation in cases:
            with self.subTest(password=password):
                assessment = analyze_password(password)

                self.assertEqual(assessment.score, 4)
                self.assertEqual(assessment.rating, "Средний")
                self.assertEqual(
                    assessment.missing_requirements,
                    (expected_recommendation,),
                )

    def test_space_does_not_count_as_special_character(self):
        assessment = analyze_password("Strong1 ")

        self.assertEqual(assessment.score, 4)
        self.assertEqual(
            assessment.missing_requirements,
            ("Добавьте специальный символ.",),
        )

    def test_cyrillic_uppercase_and_lowercase_are_supported(self):
        assessment = analyze_password("Пароль1!")

        self.assertEqual(assessment.score, 5)
        self.assertEqual(assessment.rating, "Сильный")


if __name__ == "__main__":
    unittest.main()
