# sample-repo
A sample repo for test purpose

## API

- GET /api/v1/fruits/
- GET /api/v1/vegetables/
- POST /api/v1/vegetables/
- GET /api/v1/nuts/
- POST /api/v1/nuts/

## Running with Docker

Build and start the API:

```bash
docker compose up --build -d
```

The API is served on http://localhost:8000. Check it is up:

```bash
curl http://localhost:8000/health
curl http://localhost:8000/api/v1/fruits/
```

Stop it:

```bash
docker compose down
```

### Behind a TLS-terminating egress proxy

If your build environment intercepts HTTPS with a custom CA, pass the CA
bundle as a build secret named `cacert` so `pip` can verify TLS:

```bash
docker build --secret id=cacert,src=/path/to/ca-bundle.crt -t sample-repo-api .
```
