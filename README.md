# E-commerce Backend API

A production-ready FastAPI backend project built with:

* FastAPI
* MySQL
* Redis
* JWT Authentication
* Docker
* SQLAlchemy

This project includes:

* User Authentication
* Product Management
* Cart System
* Order Management
* Redis Caching
* Pagination
* Rate Limiting
* Health Check API
* Logging Middleware
* Dockerized Deployment

---

# Tech Stack

| Technology | Purpose                 |
| ---------- | ----------------------- |
| FastAPI    | Backend Framework       |
| MySQL      | Database                |
| Redis      | Caching & Rate Limiting |
| SQLAlchemy | ORM                     |
| JWT        | Authentication          |
| Docker     | Containerization        |
| Uvicorn    | ASGI Server             |

---

# Project Structure

```txt
app/
│
├── models/
├── routers/
├── schemas/
├── services/
├── utils/
├── main.py
├── database.py
├── config.py
├── logger.py
│
Dockerfile
Docker-compose.yml
requirements.txt
.env
README.md
```

---

# Environment Variables (.env)

Create a `.env` file in project root.

Example:

```env
APP_NAME=Ecommerce API

ENV=development

DB_HOST=mysql
DB_PORT=3306
DB_NAME=ecommerce_db
DB_USER=ecom_user
DB_PASSWORD=ecom123

JWT_SECRET=mysecretkey123
JWT_EXPIRE_MIN=60

REDIS_HOST=redis
REDIS_PORT=6379
```

---

# Local Setup

## 1. Clone Project

```bash
git clone <your-repository-url>
```

---

## 2. Create Virtual Environment

```bash
python -m venv .venv
```

---

## 3. Activate Virtual Environment

### Windows

```bash
.venv\Scripts\activate
```

### Linux / Mac

```bash
source .venv/bin/activate
```

---

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 5. Run Application

```bash
uvicorn app.main:app --reload
```

---

# Docker Setup

## Run Using Docker

```bash
docker compose up --build
```

---

## Stop Containers

```bash
docker compose down
```

---

# API Documentation

Swagger Docs:

```txt
http://localhost:8000/docs
```

ReDoc:

```txt
http://localhost:8000/redoc
```

---

# Main APIs

## Authentication

| Method | Endpoint       |
| ------ | -------------- |
| POST   | /auth/register |
| POST   | /auth/login    |

---

## Products

| Method | Endpoint       |
| ------ | -------------- |
| GET    | /products      |
| GET    | /products/{id} |
| POST   | /products      |
| PUT    | /products/{id} |
| DELETE | /products/{id} |

---

## Cart

| Method | Endpoint   |
| ------ | ---------- |
| POST   | /cart      |
| GET    | /cart      |
| DELETE | /cart/{id} |

---

## Orders

| Method | Endpoint      |
| ------ | ------------- |
| POST   | /orders/place |
| GET    | /orders       |

---

# Features Implemented

## Authentication

* JWT Authentication
* Protected APIs
* Login & Registration

---

## Redis Caching

* Product List Cache
* Single Product Cache
* Cache Invalidation

---

## Pagination

```http
GET /products?page=1&limit=10
```

---

## Filtering

```http
GET /products?category=electronics
```

---

## Sorting

```http
GET /products?sort_by=price&order=desc
```

---

## Rate Limiting

Basic rate limiting added for:

```http
GET /products
```

---

## Health Check

```http
GET /health
```

Example Response:

```json
{
  "app": "ok",
  "db": "ok",
  "redis": "ok"
}
```

---

## Logging

Logs:

* Request Method
* URL
* Status Code
* Response Time
* Errors

Example:

```txt
GET /products 200 45ms
POST /orders/place 500 210ms
```

---

# Production Concepts Learned

* Environment Variables
* Docker Containers
* Docker Compose
* Redis Caching
* Health Monitoring
* Logging Middleware
* Rate Limiting
* Production vs Development Servers
* CORS Configuration

---

# Development Server

```bash
uvicorn app.main:app --reload
```

---

# Production Server Concept

```bash
gunicorn app.main:app \
-k uvicorn.workers.UvicornWorker \
-w 4
```

---

# CORS

Allowed frontend origin:

```txt
http://localhost:3000
```

---

# Author

Allwyn Jeffo Raj

B.Tech CSE (AI/ML)

Joy University
