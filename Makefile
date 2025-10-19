.PHONY: help build up down logs ps restart rebuild sh worker-sh

COMPOSE ?= docker compose
SERVICE ?=

help:
    @echo "Available targets:"
    @echo "  build        Build all services"
    @echo "  up           Start the stack in the background"
    @echo "  down         Stop and remove the stack"
    @echo "  logs         Tail logs (use SERVICE=name to filter)"
    @echo "  ps           Show service status"
    @echo "  restart      Restart the stack"
    @echo "  rebuild      Rebuild images and restart"
    @echo "  sh           Open a shell in the api container"
    @echo "  worker-sh    Open a shell in the worker container"

build:
    $(COMPOSE) build

up:
    $(COMPOSE) up -d

down:
    $(COMPOSE) down

logs:
ifdef SERVICE
    $(COMPOSE) logs -f --tail=300 $(SERVICE)
else
    $(COMPOSE) logs -f --tail=300
endif

ps:
    $(COMPOSE) ps

restart:
    $(COMPOSE) restart || true

rebuild:
    $(COMPOSE) down || true
    $(COMPOSE) build --no-cache
    $(COMPOSE) up -d

sh:
    $(COMPOSE) exec api sh

worker-sh:
    $(COMPOSE) exec worker sh
