# Password Strength Checker Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Создать учебную терминальную Python-программу, которая безопасно принимает пароль, оценивает его по пяти правилам и объясняет, как усилить слабый пароль.

**Architecture:** Чистая функция в `password_checker.py` возвращает неизменяемый структурированный результат и не выполняет ввод-вывод. `main.py` отвечает только за скрытый ввод через `getpass`, форматирование и печать результата; тесты проверяют оба слоя отдельно.

**Tech Stack:** Python 3.11, стандартная библиотека (`dataclasses`, `getpass`, `unittest`, `unittest.mock`).

**Spec:** `docs/superpowers/specs/2026-11-15-password-strength-checker-design.md`

## Global Constraints

- Использовать Python 3.11 и только стандартную библиотеку Python.
- Интерфейс и README писать на русском языке.
- Не хранить, не записывать и не выводить введённый пароль.
- Проверять ровно пять правил из спецификации; сильный пароль выполняет все пять.
- Основная ветка Git — `main`, репозиторий GitHub — приватный.

## Review Focus

- Пустая строка должна возвращать слабую оценку с пятью рекомендациями, а не вызывать исключение — тест в Task 1.
- Пароль длиной ровно 8 символов должен проходить проверку длины — тест в Task 1.
- Пробел не должен считаться специальным символом — тест в Task 1.
- Прописные и строчные Unicode-буквы, включая кириллицу, должны распознаваться — тест в Task 1.
- Секретная строка не должна появляться в выводе терминальной программы — тест в Task 2.

## File Structure

- `password_checker.py` — модель результата, правила и функция `analyze_password`.
- `main.py` — скрытый ввод, форматирование результата и точка запуска.
- `tests/test_password_checker.py` — тесты правил, баллов и рекомендаций.
- `tests/test_main.py` — тесты форматирования и безопасного взаимодействия.
- `tests/__init__.py` — делает каталог тестов импортируемым.
- `README.md` — назначение, правила, запуск, тестирование и структура проекта.

---

### Task 1: Логика оценки пароля

**Files:**
- Create: `password_checker.py`
- Create: `tests/__init__.py`
- Create: `tests/test_password_checker.py`

**Interfaces:**
- Consumes: `password: str`.
- Produces: неизменяемый `PasswordAssessment(score: int, rating: str, missing_requirements: tuple[str, ...])` и `analyze_password(password: str) -> PasswordAssessment`.

- [ ] **Step 1: Написать падающие тесты основной оценки**

В `tests/test_password_checker.py` добавить `unittest.TestCase` с проверками:

```python
def test_empty_password_is_weak_with_all_recommendations(self): ...
def test_fully_compliant_password_is_strong(self): ...  # "Strong1!"
def test_exactly_eight_characters_passes_length_rule(self): ...
def test_each_missing_character_type_has_its_recommendation(self): ...
def test_space_does_not_count_as_special_character(self): ...
def test_cyrillic_uppercase_and_lowercase_are_supported(self): ...  # "Пароль1!"
```

Зафиксировать оценки `Слабый` для 0–2 баллов, `Средний` для 3–4 и `Сильный` для 5. Использовать точные рекомендации: `Используйте не менее 8 символов.`, `Добавьте строчную букву.`, `Добавьте прописную букву.`, `Добавьте цифру.`, `Добавьте специальный символ.`

- [ ] **Step 2: Запустить тесты и подтвердить ожидаемое падение**

Run: `python -m unittest tests.test_password_checker -v`

Expected: FAIL с `ModuleNotFoundError: No module named 'password_checker'`.

- [ ] **Step 3: Реализовать минимальную модель и функцию анализа**

В `password_checker.py` создать `@dataclass(frozen=True) PasswordAssessment` и функцию `analyze_password(password: str) -> PasswordAssessment`. Специальным считать символ, для которого одновременно `not char.isalnum()` и `not char.isspace()`.

- [ ] **Step 4: Запустить тесты логики**

Run: `python -m unittest tests.test_password_checker -v`

Expected: все тесты Task 1 завершаются с `OK`.

- [ ] **Step 5: Зафиксировать этап**

```powershell
git add password_checker.py tests/__init__.py tests/test_password_checker.py
git commit -m "feat: add password strength analysis"
```

### Task 2: Безопасный терминальный интерфейс

**Files:**
- Create: `main.py`
- Create: `tests/test_main.py`

**Interfaces:**
- Consumes: `PasswordAssessment` и `analyze_password(password: str)` из Task 1.
- Produces: `format_assessment(assessment: PasswordAssessment) -> str` и `main() -> None`.

- [ ] **Step 1: Написать падающие тесты интерфейса**

В `tests/test_main.py` добавить проверки:

```python
def test_format_assessment_shows_score_rating_and_recommendations(self): ...
def test_format_assessment_congratulates_when_nothing_is_missing(self): ...
def test_main_uses_getpass_and_never_prints_the_password(self): ...
```

Последний тест подменяет `main.getpass.getpass`, `main.analyze_password` и `builtins.print`, затем подтверждает, что секрет не встречается ни в одном напечатанном аргументе.

- [ ] **Step 2: Запустить тесты и подтвердить ожидаемое падение**

Run: `python -m unittest tests.test_main -v`

Expected: FAIL с `ModuleNotFoundError: No module named 'main'`.

- [ ] **Step 3: Реализовать терминальный слой**

В `main.py` импортировать модуль `getpass`, реализовать две объявленные функции и добавить защиту `if __name__ == "__main__": main()`. Не возвращать и не печатать исходный пароль.

- [ ] **Step 4: Запустить все тесты**

Run: `python -m unittest discover -s tests -v`

Expected: все тесты Task 1 и Task 2 завершаются с `OK`.

- [ ] **Step 5: Зафиксировать этап**

```powershell
git add main.py tests/test_main.py
git commit -m "feat: add secure command-line interface"
```

### Task 3: Документация, финальная проверка и GitHub

**Files:**
- Create: `README.md`
- Modify: `.gitignore` только если проверка выявит новый локальный артефакт.

**Interfaces:**
- Consumes: команды `python main.py` и `python -m unittest discover -s tests -v`.
- Produces: инструкция для нового пользователя и опубликованная ветка `main`.

- [ ] **Step 1: Написать README**

Описать назначение, пять правил и шкалу баллов, требования Python 3.11, команды запуска и тестирования, структуру файлов и пример вывода без примера реального пароля.

- [ ] **Step 2: Проверить синтаксис и полный набор тестов**

Run: `python -m py_compile password_checker.py main.py tests/test_password_checker.py tests/test_main.py`

Expected: команда завершается с кодом 0 и без вывода.

Run: `python -m unittest discover -s tests -v`

Expected: все тесты завершаются с `OK` и без ошибок.

- [ ] **Step 3: Проверить состав репозитория**

Run: `git status --short` и `git diff --check`

Expected: только ожидаемые файлы проекта; ошибок пробелов нет.

- [ ] **Step 4: Зафиксировать README**

```powershell
git add README.md .gitignore
git commit -m "docs: add usage and testing guide"
```

- [ ] **Step 5: Отправить ветку на GitHub и проверить результат**

Run: `git push -u origin main`

Expected: ветка `main` отправлена в `trotila08/password-strength-checker`; затем `git status --short --branch` показывает чистую ветку, отслеживающую `origin/main`.
