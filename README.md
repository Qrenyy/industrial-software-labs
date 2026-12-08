# Лабораторная № 7 · Docker и Docker Compose

**Кохановкий А. А. · Вариант 18 · Музыкальный каталог**

API сохраняет треки в PostgreSQL. Его можно использовать для добавления трека, поиска по части имени исполнителя и вывода списка по жанру. Сервисы `api` и `db` общаются по отдельной bridge-сети `music-catalog-lab18`. API доступен с хоста по loopback, порт PostgreSQL доступен внутри сети. Том `catalog-data` сохраняет треки между пересозданиями контейнеров.

## Запуск

В PowerShell выполните `Copy-Item .env.example .env`, в Bash — `cp .env.example .env`. Параметры в примере предназначены для локального запуска.

```bash
docker compose config --quiet
docker compose up --build -d --wait
docker compose ps
```

Compose ждёт положительной проверки PostgreSQL перед запуском API. При старте API создаёт таблицу при необходимости. Проверка `/health` выполняет запрос к таблице.

## Проверка

```powershell
$base = 'http://localhost:8080'
Invoke-RestMethod "$base/health"
$track = @{title='Beacon'; artist='North Station'; genre='ambient'} | ConvertTo-Json
Invoke-RestMethod "$base/tracks" -Method Post -ContentType 'application/json' -Body $track
Invoke-RestMethod "$base/tracks?artist=station"
Invoke-RestMethod "$base/tracks?genre=ambient"
Invoke-RestMethod "$base/tracks?artist=station&genre=ambient"
```

| Запрос | Результат |
|---|---|
| `GET /health` | 200 и `{"status":"ok"}`, если таблица доступна |
| `POST /tracks` | 201 и созданная запись с ID; 400 при некорректных полях |
| `GET /tracks?artist=station` | Поиск подстроки без учёта регистра |
| `GET /tracks?genre=ambient` | Точное совпадение жанра без учёта регистра |
| `GET /tracks?artist=station&genre=ambient` | Записи, отвечающие обоим условиям |

Для проверки тома выполните `docker compose down`, затем снова `docker compose up -d --wait` и повторите поиск. Запись должна сохраниться. `docker compose logs api db` выводит диагностику, а `docker compose down` останавливает стенд.
