# Автоматизация тестирования GoLogin

Дипломный проект по проверке интерфейса и API сервиса GoLogin:
- **Сайт сервиса:** https://gologin.com
- **Веб-кабинет и авторизация:** https://app.gologin.com
- **Список профилей:** https://app.gologin.com/profileList
- **Сервер API:** https://api.gologin.com

## Документация проекта
- **Тест-план:** https://anastasiya-skypro.yonote.ru/share/48ea3c26-1ebf-44e3-9300-d79a5baeeaa1
- **Итоговый отчёт о тестировании:** https://anastasiya-skypro.yonote.ru/share/5052a29f-4b29-46ba-b46d-6c6268335f26

## Стек технологий
- **Python 3 + Pytest** — запуск проверок, фикстуры, параметризация и маркеры (`api`, `ui`).
- **Requests** — автоматизация REST API запросов.
- **Selenium WebDriver** — браузерные тесты с паттерном Page Object и явными ожиданиями.
- **Allure** — генерация наглядных отчётов о прогоне.
- **Flake8** — контроль оформления кода по стандарту PEP 8.

## Структура репозитория
- `pages/` — модели страниц (`login_page.py`, `profiles_page.py`).
- `test_01_*.py` — `test_07_*.py` — 7 API-проверок (User-Agent, массовое переименование, настройка прокси, экспорт в CSV, негативные сценарии).
- `test_ui_01_*.py` — `test_ui_06_*.py` — 8 UI-проверок (вход по токену, папки, редактирование профиля, теги, встроенные прокси, удаление).
- `pytest.ini` — регистрация маркеров `api` и `ui`.
- `.flake8` — правила проверки стиля кода.
- `config.py`, `conftest.py`, `requirements.txt` — конфигурация, фикстуры браузера и зависимости.

## Установка и запуск

1. Установить зависимости:
```bash
pip install -r requirements.txt
```

2. Актуализировать токены и тестовые ID в файле `config.py`.

3. Варианты запуска тестов:
- **Все тесты (15 проверок):**
```bash
pytest
```
- **Только API-тесты (7 проверок):**
```bash
pytest -m "api"
```
- **Только UI-тесты (8 проверок):**
```bash
pytest -m "ui"
```

4. Запуск с формированием отчёта Allure:
```bash
pytest --alluredir=allure-results
allure serve allure-results
```

5. Проверка стиля кода линтером:
```bash
flake8
```
