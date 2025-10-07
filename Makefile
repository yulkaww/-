# Variables
IMAGE_NAME = telegram-bot
CONTAINER_NAME = telegram-image-inverter-bot
DOCKERFILE = Dockerfile

# Default target
.PHONY: help
help:
	@echo "Available commands:"
	@echo "  make build     - Build Docker image"
	@echo "  make run       - Run container with env file"
	@echo "  make stop      - Stop running container"
	@echo "  make clean     - Remove container and image"
	@echo "  make logs      - Show container logs"
	@echo "  make shell     - Open shell in running container"

# Build Docker image
.PHONY: build
build:
	docker build -t $(IMAGE_NAME) -f $(DOCKERFILE) .

# Run container with .env file
.PHONY: run
run:
	docker run -d --name $(CONTAINER_NAME) --env-file .env $(IMAGE_NAME)

# Run in interactive mode
.PHONY: run-dev
run-dev:
	docker run -it --rm --name $(CONTAINER_NAME) --env-file .env $(IMAGE_NAME)

# Stop container
.PHONY: stop
stop:
	docker stop $(CONTAINER_NAME) || true
	docker rm $(CONTAINER_NAME) || true

# Remove container and image
.PHONY: clean
clean: stop
	docker rmi $(IMAGE_NAME) || true

# Show logs
.PHONY: logs
logs:
	docker logs -f $(CONTAINER_NAME)

# Open shell in container
.PHONY: shell
shell:
	docker exec -it $(CONTAINER_NAME) /bin/bash

# Restart container
.PHONY: restart
restart: stop run