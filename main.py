import getpass

from password_checker import PasswordAssessment, analyze_password


def format_assessment(assessment: PasswordAssessment) -> str:
    lines = [f"Оценка: {assessment.rating} ({assessment.score}/5)"]

    if assessment.missing_requirements:
        lines.append("Рекомендации:")
        lines.extend(
            f"- {recommendation}"
            for recommendation in assessment.missing_requirements
        )
    else:
        lines.append("Все требования выполнены.")

    return "\n".join(lines)


def main() -> None:
    assessment = analyze_password(getpass.getpass("Введите пароль: "))
    print(format_assessment(assessment))


if __name__ == "__main__":
    main()
