.PHONY: build test up down

build:
	python3 scripts/build_ev_catalog.py

test:
	python3 -m unittest discover -s tests -p "test_*.py" -v
	node --check public/assets/app.js
	node tests/test_calculators.js

up:
	docker compose up -d

down:
	docker compose down
