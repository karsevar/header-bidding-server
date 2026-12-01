.PHONY: build up down dev logs test ps redis-up redis-seed

DEV_COMPOSE = docker compose -f compose.yaml -f compose.dev.yaml

build:
	docker compose build

up: build
	docker compose up -d

down:
	docker compose down

dev: build
	$(DEV_COMPOSE) up

redis-up:
	$(DEV_COMPOSE) up -d --wait redis

redis-seed: redis-up
	poetry run python -m auction_server.scripts.seed_redis

logs:
	docker compose logs -f

ps:
	docker compose ps

test:
	poetry run pytest
