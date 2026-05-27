.PHONY: help install test lint format clean migrate run docker-up docker-down

help:
	@echo "Fur GroomMed - Available Commands"
	@echo "=================================="
	@echo "install       - Install dependencies"
	@echo "install-dev   - Install development dependencies"
	@echo "test          - Run tests with pytest"
	@echo "test-cov      - Run tests with coverage report"
	@echo "lint          - Run flake8 linter"
	@echo "format        - Format code with black and isort"
	@echo "migrate       - Run database migrations"
	@echo "run           - Run development server"
	@echo "docker-up     - Start Docker containers"
	@echo "docker-down   - Stop Docker containers"
	@echo "clean         - Remove Python cache and build files"
	@echo "logs          - Create logs directory"

install:
	pip install -r requirements.txt

install-dev:
	pip install -r requirements-dev.txt

test:
	pytest -v

test-cov:
	pytest --cov=. --cov-report=html --cov-report=term-missing

lint:
	flake8 .

format:
	black .
	isort .

migrate:
	python manage.py makemigrations
	python manage.py migrate

run:
	python manage.py runserver

docker-up:
	docker-compose up --build

docker-down:
	docker-compose down

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf htmlcov/
	rm -rf .pytest_cache/
	rm -rf .coverage

logs:
	mkdir -p logs
