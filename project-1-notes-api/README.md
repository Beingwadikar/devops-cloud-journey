# Notes API

A simple REST API built with FastAPI and SQLite, developed as part of my DevOps and Cloud learning journey.

## Current Status

- FastAPI endpoints: Completed
- SQLite storage: Completed
- Automated testing: 8 tests passed
- Docker: Planned
- CI/CD and AWS deployment: Planned

## Features

- Create and list notes
- Retrieve an individual note
- Delete notes
- Validate note input
- Keep notes stored after server restarts

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Check API health |
| POST | `/notes` | Create a note |
| GET | `/notes` | List notes |
| GET | `/notes/{note_id}` | Retrieve a note |
| DELETE | `/notes/{note_id}` | Delete a note |

## Run Locally

1. Create and activate a Python virtual environment.
2. Install dependencies from `requirements.txt`.
3. Start the API using Uvicorn.
4. Open `http://localhost:8000/docs` to explore the endpoints.

## Testing

Automated tests use temporary SQLite databases to keep test data separate.

**Latest result:** 8 tests passed.

## What I Learned

- SQLite preserves data across server restarts.
- Separating API and database logic makes the code easier to maintain.
- Parameterized SQL queries help prevent SQL injection.
- Automated tests help verify expected behavior.

## Next Step

Package the Notes API using Docker.