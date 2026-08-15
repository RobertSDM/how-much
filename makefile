.PHONY: clean



up:
	docker compose up $(SERVICE)

clean:
	docker compose down
	docker compose build
	