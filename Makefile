.PHONY: help clean clean-build clean-pyc clean-test lint test test-all coverage docs release dist

help:
	@echo "clean - remove all build, test, coverage and Python artifacts"
	@echo "clean-build - remove build artifacts"
	@echo "clean-pyc - remove Python file artifacts"
	@echo "clean-test - remove test and coverage artifacts"
	@echo "lint - check style with ruff"
	@echo "test - run tests quickly with the default Python"
	@echo "test-all - run tests on every Python version with tox"
	@echo "coverage - check code coverage quickly with the default Python"
	@echo "docs - generate Sphinx HTML documentation, including API docs"
	@echo "release - package and upload a release"
	@echo "dist - package"

clean: clean-build clean-pyc clean-test

clean-build:
	rm -fr build/
	rm -fr dist/
	rm -fr *.egg-info

clean-pyc:
	find . -name '*.pyc' -exec rm -f {} +
	find . -name '*.pyo' -exec rm -f {} +
	find . -name '*~' -exec rm -f {} +
	find . -name '__pycache__' -exec rm -fr {} +

clean-test:
	rm -fr .tox/
	rm -fr .pytest_cache/
	rm -f .coverage
	rm -fr htmlcov/

lint:
	uv run --group dev ruff check .

test:
	uv run --group dev pytest

test-all:
	uvx --with tox-uv tox

coverage:
	uv run --group dev --with coverage coverage run --source walker -m pytest
	uv run --with coverage coverage report -m
	uv run --with coverage coverage html
	open htmlcov/index.html

docs:
	rm -f docs/walker.rst
	rm -f docs/modules.rst
	uv run --group docs sphinx-apidoc -o docs/ walker
	$(MAKE) -C docs clean
	$(MAKE) -C docs html SPHINXBUILD="uv run --group docs sphinx-build"
	open docs/_build/html/index.html

release: dist
	uv publish

dist: clean
	uv build
	ls -l dist
