import getpass
import warnings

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
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("error", getpass.GetPassWarning)
            password = getpass.getpass("Введите пароль: ")
    except getpass.GetPassWarning:
        print(
            "Не удалось безопасно скрыть ввод пароля. "
            "Запустите программу в обычном терминале."
        )
        return

    assessment = analyze_password(password)
    print(format_assessment(assessment))


if __name__ == "__main__":
    main()
