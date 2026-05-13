install:
	pip install -r requirements.txt

run:
	cd Backend &&
	uvicorn app.main:app --reload

test:
	python -m pytest tests/

test-cov:
	pytest --cov=app tests/