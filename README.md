# FastAPI Boilerplate

A production-ready FastAPI boilerplate with PostgreSQL, SQLModel ORM, Alembic migrations, and JWT authentication.

## Project Structure

```
project/
│
├── app/
│   ├── main.py              # FastAPI application entry point
│   │
│   ├── api/                  # API Routers
│   │   ├── __init__.py
│   │   ├── auth.py          # Authentication endpoints
│   │   └── deps.py          # Dependency injection (get_current_user, etc.)
│   │
│   ├── core/                 # Global app foundation
│   │   ├── config.py         # App settings (env variables)
│   │   ├── constants.py      # App-level constants (API config, messages)
│   │   └── security.py       # JWT + password hashing
│   │
│   ├── db/                   # Database layer
│   │   ├── config.py         # DB-specific configuration
│   │   ├── base.py           # SQLModel metadata imports
│   │   └── session.py        # Async engine + SessionLocal
│   │
│   ├── models/               # SQLAlchemy/SQLModel models
│   │   └── user.py
│   │
│   ├── schemas/              # Pydantic schemas
│   │   └── user.py
│   │
│   └── services/             # Business logic
│       └── user_service.py
│
├── alembic/                  # Database migrations
├── .env                      # Environment variables (not in git)
├── sample.env                # Environment template
└── requirements.txt          # Python dependencies
```

## Prerequisites

- **Python 3.12** (tested and recommended)
- PostgreSQL 14+

## Setup Instructions

### 1. Clone the Repository

```bash
git clone <repository-url>
cd fastapi-boilerplate
```

### 2. Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Copy the sample environment file and update with your settings:

```bash
# On Windows:
copy sample.env .env

# On macOS/Linux:
cp sample.env .env
```

Edit `.env` with your settings:

```env
DATABASE_URL=postgresql://username:password@localhost:5432/myapp
ECHO=False
SECRET_KEY=your-secret-key-change-in-production
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

| Variable | Description | Example |
|----------|-------------|---------|
| `DATABASE_URL` | PostgreSQL connection string | `postgresql://user:pass@localhost:5432/dbname` |
| `ECHO` | Enable SQL query logging | `True` or `False` |
| `SECRET_KEY` | JWT signing key (use a strong random string) | `your-super-secret-key` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiration time in minutes | `30` |

### 5. Create Database

Connect to PostgreSQL and create the database:

```sql
CREATE DATABASE myapp;
```

### 6. Run Database Migrations

```bash
# Create initial migration (first time only)
alembic revision --autogenerate -m "initial"

# Apply migrations
alembic upgrade head

# Rollback last migration
alembic downgrade -1

# Delete all tables
alembic downgrade base
```

### 7. Start the Application

```bash
# Development server with auto-reload
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at:
- API: http://localhost:8000/api
- Swagger Docs: http://localhost:8000/api/docs
- Health Check: http://localhost:8000/api/health
- Database Check: http://localhost:8000/api/db

## Authentication

The API uses JWT (JSON Web Token) for authentication.

### Register a New User

```bash
curl -X POST "http://localhost:8000/api/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "yourpassword",
    "full_name": "John Doe"
  }'
```

### Login

```bash
curl -X POST "http://localhost:8000/api/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=user@example.com&password=yourpassword"
```

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### Access Protected Endpoints

Include the token in the Authorization header:

```bash
curl -X GET "http://localhost:8000/api/auth/me" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## Development

### Running Migrations

```bash
# Create a new migration after model changes
alembic revision --autogenerate -m "description of changes"

# Apply migrations
alembic upgrade head

# Rollback last migration
alembic downgrade -1
```

### Adding New Models

1. Create model file in `app/models/` (e.g., `app/models/product.py`)
2. Import and export in `app/models/__init__.py`
3. Run `alembic revision --autogenerate -m "add product model"`
4. Apply with `alembic upgrade head`

### Project Dependencies

| Package | Purpose |
|---------|---------|
| `fastapi` | Web framework |
| `uvicorn` | ASGI server |
| `sqlmodel` | ORM (SQLAlchemy + Pydantic) |
| `alembic` | Database migrations |
| `asyncpg` | Async PostgreSQL driver |
| `psycopg2-binary` | Sync PostgreSQL driver (for Alembic) |
| `python-dotenv` | Environment variable loading |
| `python-jose` | JWT token handling |
| `bcrypt` | Password hashing |
| `pydantic-settings` | Settings management |

## API Endpoints

### Health & Status

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/api/health` | Health check | No |
| GET | `/api/db` | Database connection check | No |

### Authentication

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | `/api/auth/register` | Register new user | No |
| POST | `/api/auth/login` | Login and get token | No |
| GET | `/api/auth/me` | Get current user info | Yes |

## Features

- **FastAPI** - Modern, high-performance web framework
- **SQLModel** - SQLAlchemy + Pydantic integration
- **Alembic** - Database migrations
- **JWT Authentication** - Secure token-based auth
- **Async PostgreSQL** - High-performance database driver
- **Pydantic Settings** - Type-safe configuration
- **Python 3.12** - Latest Python features

## Customization

1. Update `pyproject.toml` with your project name
2. Modify models in `app/models/` for your domain
3. Add enums to respective model files (not in constants.py)
4. Create new API routers in `app/api/`
5. Add business logic in `app/services/`

## License

MIT License
