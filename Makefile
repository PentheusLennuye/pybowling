# concise_and_catchy_name/Makefile Copyright 2025 George Cummings
#
# Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in
# compliance with the License. You may obtain a copy of the License at
#
#    http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software distributed under the License
# is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
# implied. See the License for the specific language governing permissions and limitations under the
# License.

.DEFAULT_GOAL := unittest
.SILENT:

# ┌─────────────────────────────────────────────────────────────────────┐
# │                            Variables                                │
# └─────────────────────────────────────────────────────────────────────┘

# Directories ──────────────────────────────────────────────────────────

EXAMPLES = src/examples
ME = src/concise_and_catchy_name

# Git Commands ─────────────────────────────────────────────────────────

CHANGED_PYTHON_FILES=$(shell git diff --name-only main src tests | grep -E ".py\b")
CHANGED_JSON_FILES=$(shell git diff --name-only main src tests | grep -E ".json\b")
CHANGED_YAML_FILES=$(shell git diff --name-only main src tests | grep -E ".yaml\b")
CHANGED_DOC_FILES=$(shell git diff --name-only README.md docs/content)

# ┌────────────────────────────────────────────────────────────────────┐
# │                             Targets                                │
# └────────────────────────────────────────────────────────────────────┘

# Environment and Repository ───────────────────────────────────────────

.PHONY: githooks
githooks:
	scripts/githook_setup.sh

.PHONY: venv
venv:
	uv add --dev mkdocstrings mkdocstrings-python pylint-venv pyright \
 	pytest pytest-bdd pytest-cov pytest-mock ruff yamllint zensical

.PHONY: git
git:
	if [ ! -d .git ]; \
	  then \
	    git init .; git add .; git commit -m'Initial commit'; \
	    git remote add origin $(ME); \
	fi

.PHONY: init
init: venv git githooks
	echo "Now modify the SECURITY.md file to reflect the reality of the project."

.PHONY: setup
setup: githooks
	uv sync

# Version Control ──────────────────────────────────────────────────────

.PHONY: version-control
version-control:
	uv run scripts/version_control.sh

# Linting ──────────────────────────────────────────────────────────────

.PHONY: lint-python
lint-python:
	uv run ruff check $(CHANGED_PYTHON_FILES)

.PHONY: lint-yaml
lint-yaml:
	uv run yamllint $(CHANGED_YAML_FILES)

.PHONY: lint-json
lint-json:
	uv run python -m json.tool $(CHANGED_JSON_FILES) > /dev/null

lint: lint-python lint-yaml lint-json

# Testing ──────────────────────────────────────────────────────────────

.PHONY: unittest
unittest:
	echo "Running python unit tests."; \
	uv run python -m pytest

.PHONY: coverage
coverage:
	echo "Running python unit tests for all green at 100% coverage."; \
	uv run python -m pytest --cov --cov-report=term-missing | grep 'TOTAL.*100%'

.PHONY: detail
detail:
	echo "Running python unit tests for all green at 100% coverage."; \
	uv run python -m pytest --cov --cov-report=term-missing

.PHONY: tests
tests: unittest coverage

# Documentation --------------------------------------------------------------
.PHONY: docserve
docserve:
	uv run zensical serve

.PHONY: publish
publish:
	uv run mkdocs gh-deploy

