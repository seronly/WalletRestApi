# Wallet REST API
Реализация тестового задания "REST API для работы с кошельками пользователей".

## Стек

- **FastAPI** — веб-фреймворк
- **SQLAlchemy** — ORM
- **PostgreSQL** — база данных
- **Alembic** — миграции
- **asyncpg** — асинхронный драйвер PostgreSQL
- **Docker + Docker Compose** — контейнеризация


## Запуск

1. Скопировать `.env.example` в `.env`:

   ```bash
   cp .env.example .env
   ```

2. Запустить сервисы:

   ```bash
   docker compose up --build
   ```

   При старте контейнер приложения автоматически применит миграции (`alembic upgrade head`) перед запуском сервера.

3. API будет доступен на `http://localhost:8000`. Документация на `http://localhost:8000/docs`

## Проверка работоспособности

```bash
curl http://localhost:8000/health
```

## Переменные окружения

| Переменная      | Описание                           | Значение по умолчанию       |
|-----------------|------------------------------------|-----------------------------|
| `DB_HOST`       | Хост базы данных                   | `db`                        |
| `DB_PORT`       | Порт базы данных                   | `5432`                      |
| `DB_DATABASE`   | Имя базы данных                    | —                           |
| `DB_USER`       | Пользователь базы данных           | —                           |
| `DB_PASSWORD`   | Пароль пользователя базы данных    | —                           |
| `DEBUG`         | Режим отладки                      | `false`                     |
| `APP_PORT`      | Порт приложения                    | `8000`                      |

## Endpoints

### Создать кошелёк

**`POST /api/v1/wallets/create`**

**Пример ответа**

```json
{
  "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
  "created_at": "2026-08-23T12:00:00Z"
}
```

### Получить баланс кошелька

**`GET /api/v1/wallets/{wallet_uuid}`**

**Пример ответа**

```json
{
  "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
  "balance": 1000.00
}
```

### Изменить баланс кошелька

**`POST /api/v1/wallets/{wallet_uuid}/operation`**

**Пример запроса**

```json
{
  "operation_type": "DEPOSIT",
  "amount": 1000
}
```

`operation_type` принимает значения `DEPOSIT` или `WITHDRAW`.

**Пример ответа**

```json
{
  "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
  "balance": 2000.00
}
```
