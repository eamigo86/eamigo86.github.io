# Common tasks for this site. Run `make` or `make help` to list them.
PYTHON ?= python3

.DEFAULT_GOAL := help
.PHONY: help serve build test check refresh pending next-tag publish clean

help: ## List the available commands
	@awk 'BEGIN {FS = ":.*## "} /^[a-z-]+:.*## / {printf "  %-10s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

serve: ## Build the site and serve it at http://127.0.0.1:8000
	$(PYTHON) build.py --serve

build: ## Build the site into dist/ in strict mode
	$(PYTHON) build.py --release

test: ## Run the test suite
	$(PYTHON) -m unittest discover -s tests -v

check: test build ## Run what CI runs on every push: the tests and a strict build

refresh: ## Refresh data/github.json (stars, repositories, contributions) and rebuild
	$(PYTHON) build.py --refresh-github

pending: ## Show the commits that are not published yet
	@git log --oneline "$$(git describe --tags --abbrev=0)..HEAD" | grep . || echo "Nothing to publish."

next-tag: ## Print the tag the next release would get
	@$(PYTHON) release.py

publish: test ## Publish the site: tag the pushed main with the next version and push the tag
	@test -z "$$(git status --porcelain)" || { echo "Working tree is not clean: commit or stash your changes first."; exit 1; }
	@test "$$(git rev-parse HEAD)" = "$$(git rev-parse origin/main)" || { echo "HEAD is not the pushed main: push main first."; exit 1; }
	@tag=$$($(PYTHON) release.py) && git tag "$$tag" && git push origin "$$tag" && echo "Published $$tag"

clean: ## Remove the generated dist/ folder
	rm -rf dist
