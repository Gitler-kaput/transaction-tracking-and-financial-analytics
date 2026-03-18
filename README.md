# Transaction Insight API

Transaction Insight API is a backend pet project built with FastAPI, PostgreSQL, SQLAlchemy, Docker, and Pytest.

The project simulates a small fintech analytics service: it stores users, categories, and transactions, and provides summary statistics by user and by category.

## Why this project

I built this project to practice backend development with a production-like stack and to model a real financial domain instead of a generic CRUD app.

It demonstrates:
- REST API design with FastAPI
- Relational database design with PostgreSQL
- ORM usage with SQLAlchemy
- Containerized local development with Docker
- Automated testing with Pytest
- Financial summary aggregation logic

## Features

- Create and list users
- Create and list categories
- Create and list transactions
- Validate duplicate users and categories
- Validate transaction relations
- Get transaction summary for a user
- Interactive API docs with Swagger
- Automated API tests

## Tech Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Docker Compose
- Pytest
- Pydantic

## Project Structure

```text
transaction_insight/
|--app/
|   |-- api/
|   |   |-- routes/
|   |-- crud/
|   |-- models/
|   |--schemas/
|   |-- config.py
|   |-- db.py
|   |-- main.py
|-- tests/
|-- Dockerfile
|-- docker-compose.yml
|-- requirements.txt
|-- README.md
```

## Implemented Endpoints

### Users
- `POST /users/` - create user
- `GET /users/` - list users

### Categories
- `POST /categories/` - create category
- `GET /categories/` - list categories

### Transactions
- `POST /transactions/` - create transaction
- `GET /transactions/` - list transactions
- `GET /transactions/summary/{user_id}` - get aggregated transaction summary for a user

## Example Workflow

### 1. Create user

```json
{
  "username": "bogdan",
  "email": "bogdan@example.com"
}
```

### 2. Create category

```json
{
  "name": "Food"
}
```

### 3. Create transaction

```json
{
  "amount": 450.50,
  "description": "Lunch at cafe",
  "user_id": 1,
  "category_id": 1
}
```

### 4. Get user summary

`GET /transactions/summary/1`

Example response:

```json
{
  "user_id": 1,
  "total_transactions": 3,
  "total_amount": 650.00,
  "by_category": [
    {
      "category": "Food",
      "total_amount": 500.00
    },
    {
      "category": "Transport",
      "total_amount": 150.00
    }
  ]
}
```

## Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/Gitler-kaput/transaction-tracking-and-financial-analytics.git
cd transaction_insight
```

### 2. Start PostgreSQL with Docker

```bash
docker compose up -d
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the server

```bash
python -m uvicorn app.main:app --reload
```

### 5. Open API docs

- Swagger UI: `http://127.0.0.1:8000/docs`
- OpenAPI schema: `http://127.0.0.1:8000/openapi.json`

## Running Tests

```bash
python -m pytest -v
```

At the moment, the project includes tests for:
- users
- categories
- transactions
- summary endpoint

## Current Status

Implemented:
- Core API endpoints
- Database models and relationships
- Transaction summary aggregation
- Dockerized PostgreSQL
- Automated tests

Planned improvements:
- Alembic migrations
- Filtering transactions by date/category
- Monthly analytics
- Suspicious transaction scoring
- CI pipeline with GitHub Actions
- Better error codes for duplicate resources

## What makes this project interesting

This project is not just a CRUD service. It is focused on a fintech-like domain and includes aggregation logic, relational validation, testing, and a backend structure that is closer to a real service.

## Author

Bogdan Komelkov

## License

This project is licensed under the MIT License.



