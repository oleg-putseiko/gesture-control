.PHONY: cleanup setup

cleanup:
	@chmod +x ./scripts/cleanup.sh
	@bash ./scripts/cleanup.sh

setup:
	@chmod +x ./scripts/*.sh
	@bash ./scripts/setup.sh
