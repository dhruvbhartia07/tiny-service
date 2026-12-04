# Tiny HTTP service

With Docker and the Compose plugin running, start the service from this directory:

```sh
docker compose up --build -d
```

Run `docker compose ps` and look for `(healthy)`. Try both endpoints locally:

```sh
curl http://127.0.0.1:8080/health
curl http://127.0.0.1:8080/hello
```

`/health` returns `{"status": "ok"}`. `/hello` returns `{"message": "Hello!"}`.
Docker restarts the service if its process exits.

Run `docker compose down` to stop it.
The first build may download the public Python image.
