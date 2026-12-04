# Лабораторные работы по Python 11–21

Студент: Козлик Максим Александрович, группа 120301-ИТа-о24. Тема примеров — список задач. Вариант не назначен, тема выбрана самостоятельно.

Это упрощённые учебные примеры, а не полная реализация всех требований методички. Например, в №11 используется SQLite вместо PostgreSQL и не реализован CDN; №14 хранит данные в памяти; в №16 и №17 реализована только часть возможностей; в №19–21 показана небольшая система из шлюза и сервиса, без всех требуемых паттернов и интеграций.

## Подготовка в PyCharm

1. Распакуйте архив и откройте папку `python-labs-11-21` через File → Open.
2. Создайте или выберите интерпретатор Python 3.10–3.12 в настройках проекта (при необходимости установите Python с python.org).
3. В терминале PyCharm установите зависимости: `python -m pip install -r requirements.txt`.
4. Для каждой работы перейдите в её папку командой `cd имя_папки` и запускайте команды ниже. `cd ..` возвращает в общую папку.

## Запуск

- №11: `cd lab11_sql`, затем `python main.py`. Создаётся локальная база SQLite.
- №12: `cd lab12_orm`, затем `python main.py`.
- №13: установите и запустите Docker Desktop, в папке `lab13_mongo_redis` выполните `docker compose up -d`, затем `python main.py`. Остановка: `docker compose down`.
- №14: `cd lab14_fastapi`, затем `python -m uvicorn main:app --reload`; документация: http://127.0.0.1:8000/docs. Данные исчезают при остановке.
- №15: `cd lab15_flask`, затем `python app.py`; откройте http://127.0.0.1:5000.
- №16: `cd lab16_django`, затем `python manage.py makemigrations tasks`, `python manage.py migrate`, `python manage.py runserver`; откройте http://127.0.0.1:8000. Для админки: `python manage.py createsuperuser`, адрес /admin/.
- №17: создайте бота через @BotFather в Telegram. В PowerShell укажите `$env:BOT_TOKEN="ваш_токен"`, перейдите в `lab17_bot` и запустите `python main.py`. Токен никому не отправляйте и не записывайте в репозиторий. Данные хранятся в памяти.
- №18: `cd lab18_tests`, затем `python -m pytest -q`.
- №19–21: в папке `lab19_20_21_project` выполните `docker compose up --build`. Шлюз доступен на http://localhost:5001/tasks. Проверки: `python -m pytest -q` (после установки зависимостей). Остановка: `docker compose down`. Данные сохраняются в Docker volume.

Пример запроса к итоговому проекту в PowerShell:

```powershell
Invoke-RestMethod -Uri http://localhost:5001/tasks -Method Post -ContentType 'application/json' -Body '{"title":"Изучить Python"}'
Invoke-RestMethod -Uri http://localhost:5001/tasks
```

## Загрузка на GitHub

1. Войдите в GitHub, нажмите **New repository**, задайте имя, например `python-labs-11-21`, и создайте пустой репозиторий.
2. Откройте его страницу, выберите **Add file → Upload files** и перетащите содержимое папки `python-labs-11-21` (не сам ZIP). Убедитесь, что переданы также `.github` и `.gitignore`; при необходимости добавьте их отдельно. Нажмите **Commit changes**.
3. Скопируйте адрес репозитория из браузера и отправьте преподавателю.

Не загружайте токен Telegram, папку `.venv`, базы данных и личные файлы. Репозиторий можно сделать приватным и предоставить преподавателю доступ, если он этого требует.
