.PHONY: cleanup setup start

cleanup:
	@chmod +x ./scripts/cleanup.sh
	@bash ./scripts/cleanup.sh

setup:
	@chmod +x ./scripts/*.sh
	@bash ./scripts/setup.sh

start:
	@chmod +x ./scripts/*.sh
	@bash ./scripts/start.sh
