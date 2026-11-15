from dataclasses import dataclass


@dataclass(frozen=True)
class PasswordAssessment:
    score: int
    rating: str
    missing_requirements: tuple[str, ...]


def analyze_password(password: str) -> PasswordAssessment:
    requirements = (
        (len(password) >= 8, "Используйте не менее 8 символов."),
        (any(char.islower() for char in password), "Добавьте строчную букву."),
        (any(char.isupper() for char in password), "Добавьте прописную букву."),
        (any(char.isdigit() for char in password), "Добавьте цифру."),
        (
            any(not char.isalnum() and not char.isspace() for char in password),
            "Добавьте специальный символ.",
        ),
    )

    score = sum(is_met for is_met, _ in requirements)
    missing_requirements = tuple(
        recommendation
        for is_met, recommendation in requirements
        if not is_met
    )

    if score == 5:
        rating = "Сильный"
    elif score >= 3:
        rating = "Средний"
    else:
        rating = "Слабый"

    return PasswordAssessment(
        score=score,
        rating=rating,
        missing_requirements=missing_requirements,
    )
