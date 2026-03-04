# Живучий бэкенд (Resilient Backend) 🚀

Базовый паттерн **Health Check** с использованием FastAPI, Redis и Docker Compose. Проект демонстрирует реализацию принципа "Fail Fast" и мониторинг зависимостей в распределенных системах.

## Ключевые возможности
- **Fail Fast Configuration**: Использование `pydantic-settings` для валидации переменных окружения при запуске.
- **Smart Health Check**: Эндпоинт `/health`, который проверяет доступность Redis с настроенным таймаутом.
- **Docker Orchestration**: Настроенный `healthcheck` в Docker Compose для автоматического мониторинга состояния сервиса.

## Технологический стек
- Python 3.11
- FastAPI
- Redis
- Pydantic Settings
- Docker & Docker Compose

## Как запустить

1. **Клонируйте репозиторий**:
   ```bash
   git clone <repository-url>
   cd "Живучий бэкенд"
   ```

2. **Запустите систему через Docker Compose**:
   ```bash
   docker compose up -d --build
   ```
   *Примечание: API будет доступно по адресу http://localhost:8081, Redis — на порту 6381 (настроено для предотвращения конфликтов).*

3. **Проверьте состояние**:
   ```bash
   curl http://localhost:8081/health
   ```

## Тестирование отказоустойчивости

1. **Остановите Redis**:
   ```bash
   docker compose stop redis
   ```
2. **Проверьте статус API**:
   Эндпоинт `/health` начнет возвращать `503 Service Unavailable`. Через 30 секунд (3 попытки по 10с) Docker пометит контейнер как `unhealthy`.
   ```bash
   docker compose ps
   ```

3. **Восстановите Redis**:
   ```bash
   docker compose start redis
   ```
   Docker автоматически вернет статус `healthy`.
