# FastAPI MongoDB Read API

Uses local MongoDB database `profiles_db` and collection `resumes`.

## Setup

Copy the example env file and put your MongoDB credentials in `.env` (not committed):

```bash
cp .env.example .env
```

Example `.env`:

```text
MONGODB_URL=mongodb://USER:PASSWORD@host.docker.internal:27017/?authSource=admin
MONGODB_DB=profiles_db
MONGODB_COLLECTION=resumes
```

## Run

```bash
docker compose up --build
```

Open:

```text
http://localhost:8000/docs
```

Get a resume by MongoDB `_id`:

```bash
curl http://localhost:8000/resumes/thomas-lee
```

## Test

```bash
docker compose run --rm api pytest
```
