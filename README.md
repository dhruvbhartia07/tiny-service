# Tiny HTTP service

Run the commands below from the repository root. Both methods use port `8080`, so stop one before starting the other.

## Run locally with Python

Use Python 3.13 to match the Docker image. The service uses only the Python standard library, so there are no packages to install.

```sh
python app.py
```

The server runs in the foreground and listens on all interfaces on port `8080`. Try the endpoint checks below from another terminal. Press `Ctrl+C` in the server terminal to stop it.

## Build and run with Docker Compose

Install Docker with Docker Compose and make sure the Docker engine is running. Build the service image from the repository's `Dockerfile`, then start the container in the background.

```sh
docker compose up --build -d
docker compose ps
```

The first build may download the public Python image.

Wait for `docker compose ps` to show `(healthy)`. Compose publishes the service at `127.0.0.1:8080` on the host and restarts the container if it exits unexpectedly. Use `docker compose logs service` to view its logs and `docker compose down` to stop and remove the container.

## Check the endpoints

```sh
curl http://127.0.0.1:8080/health
curl http://127.0.0.1:8080/hello
```

`/health` returns `{"status": "ok"}`. `/hello` returns `{"message": "Hello!"}`.

## Unit tests

Run the tests from the repository root with Python. The tests use the standard library and run without a listening server.

```sh
python -B -m unittest -v
```
