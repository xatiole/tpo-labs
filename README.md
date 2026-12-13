# TPO lab 09

Автоматический запуск модульных тестов из лабораторной работы 6.

В проекте проверяются сложение, деление, исключение при нулевом делителе и определение простого числа. Всего 18 сценариев.

## Локальный запуск

`powershell
python -m pip install -r requirements.txt
python -m pytest lab06 -v
`

## GitHub Actions

Файл .github/workflows/run-tests.yml запускает проверки при push, pull_request и вручную через Actions. Среда Ubuntu, Python 3.14.

Папка lab06 содержит исходный код Calculator и его тесты. conftest.py и run.py сохранены из общего учебного проекта. Для этих модульных проверок браузерные фикстуры не запускаются.
