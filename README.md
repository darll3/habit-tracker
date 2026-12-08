```markdown

\# Трекер привычек (Habit Tracker)



Веб-приложение на \*\*Flask\*\* и \*\*MySQL 8.0\*\*, упакованное в многоконтейнерную сборку через \*\*Docker Compose\*\*. Позволяет добавлять привычки, увеличивать счётчик выполнения (`+1`) и удалять записи. Данные хранятся в именованном томе Docker `habit\_data`.



\## Состав проекта



\- `app/app.py` — веб-приложение на Flask и подключение к MySQL через `PyMySQL` (`utf8mb4`).

\- `app/requirements.txt` — зависимости Python (`Flask`, `PyMySQL`, `cryptography`).

\- `Dockerfile` — сборка образа приложения на базе `python:3.12-slim`.

\- `docker-compose.yml` — описание сервисов `web` и `db`, сети, healthcheck для MySQL и тома `habit\_data`.

\- `.env.example` — шаблон переменных окружения.

\- `.gitignore` — список исключений для Git (включая `.env` и дампы `\*.sql`).



\## Требования



\- Установленный и запущенный \*\*Docker Desktop\*\* (включая `docker compose`).

\- Установленный \*\*Git\*\* для клонирования репозитория.



\## Развёртывание и запуск



1\. Склонируйте репозиторий и перейдите в папку проекта:



&#x20;  ```bash

&#x20;  git clone <ССЫЛКА\_НА\_РЕПОЗИТОРИЙ>

&#x20;  cd habit-tracker



```



2\. Создайте локальный файл `.env` на основе `.env.example`:

\* \*\*Windows (PowerShell):\*\*

```powershell

Copy-Item .env.example .env



```





\* \*\*Linux / macOS:\*\*

```bash

cp .env.example .env



```









При необходимости откройте `.env` и задайте свои значения для `DB\_PASSWORD` и `MYSQL\_ROOT\_PASSWORD`.

3\. Соберите образ приложения и запустите сервисы в фоновом режиме:

```bash

docker compose up -d --build



```





4\. Дождитесь перехода контейнера базы данных в статус `healthy` и откройте в браузере:

```text

http://localhost:8002



```







\## Проверка работы и управление



\* Проверить статус контейнеров:

```bash

docker compose ps



```





\* Посмотреть логи приложения и базы данных:

```bash

docker compose logs -f



```





\* Остановить контейнеры с \*\*сохранением\*\* данных в томе `habit\_data`:

```bash

docker compose down



```





\* Остановить контейнеры и \*\*удалить\*\* том вместе со всеми данными базы:

```bash

docker compose down -v



```







\## Резервное копирование и восстановление БД



\* Снять дамп базы `habits` в файл `dump.sql`:

```bash

docker compose exec -T db mysqldump --no-tablespaces -uroot -p<ROOT\_ПАРОЛЬ> habits > dump.sql



```





\* Восстановить дамп в базу `habits`:

```powershell

Get-Content .\\dump.sql -Raw | docker compose exec -T db mysql -uroot -p<ROOT\_ПАРОЛЬ> --default-character-set=utf8mb4 habits



```



