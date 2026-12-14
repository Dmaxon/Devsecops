# DevSecOps Stack

[![DevSecOps Checks](https://github.com/Dmaxon/Devsecops/actions/workflows/devsecops.yml/badge.svg)](https://github.com/Dmaxon/Devsecops/actions)

Учебный/практический DevSecOps-проект с веб-приложением на **FastAPI**, базой данных **PostgreSQL 16** и обратным прокси **Nginx 1.27-alpine**, дополненный автоматическими проверками безопасности в **GitHub Actions**.

## Стек и архитектура

- **API (`app/`):** FastAPI на Python (`python:3.12-slim`, запускается через `uvicorn main:app` на порту `8000`)
- **База данных:** `postgres:16-alpine` (внутренний порт `5432`)
- **Reverse Proxy (`nginx/`):** `nginx:1.27-alpine` (пробрасывает внешний порт `8080` на внутренний порт `80`)
- **Оркестрация:** Docker Compose (`docker-compose.yml`) с конфигурацией через переменные окружения (`.env` / `.env.example`)
- **CI/CD:** GitHub Actions workflow **DevSecOps Checks** (`.github/workflows/devsecops.yml`)

## Меры безопасности и hardening

- **Запуск от непривилегированного пользователя:** контейнер приложения работает под пользователем `appuser` (`UID 10001`) вместо `root`
- **Ограничение окружения контейнеров:** политики `read_only`, `tmpfs` и `cap_drop: ALL` для снижения поверхности атаки
- **Защищённые заголовки Nginx и скрытие версии:** отдаёт `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY` и `Referrer-Policy: strict-origin-when-cross-origin` без раскрытия версии сервера
- **Работа с секретами:** локальные параметры вынесены в `.env` (исключён из репозитория через `.gitignore`), а коммиты проверяются на утечки секретов
- **Автоматические сканеры в CI:**
  - **Gitleaks** — поиск секретов в коде и истории репозитория
  - **Bandit** — статический анализ безопасности Python-кода
  - **Hadolint** — проверка `Dockerfile` на ошибки и плохие практики
  - **Trivy** — сканирование зависимостей и образа на уязвимости (`HIGH` / `CRITICAL`)

## Локальный запуск и проверка

1. Подготовьте файл окружения на основе `.env.example` (если ещё не создан): `cp .env.example .env`
2. Соберите образы и запустите стек: `COMPOSE_BAKE=false docker compose up -d --build`
3. Проверьте контейнеры: `docker compose ps`
4. Проверьте ответ через Nginx: `curl -i -s http://localhost:8080/`
