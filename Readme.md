# 📞 Phonebook Auth API

RESTful API for a phonebook application with JWT authentication, built with FastAPI and PostgreSQL.

## 🚀 Technologies

- **FastAPI** - Modern web framework for building APIs
- **PostgreSQL** - Relational database
- **SQLAlchemy** - ORM for database operations
- **JWT (JSON Web Tokens)** - Token-based authentication
- **Bcrypt** - Secure password hashing
- **Docker & Docker Compose** - Application containerization
- **Pytest** - Automated testing framework
- **Pydantic** - Data validation and settings management

## 📋 Features

- ✅ User registration (signup)
- ✅ Authentication with JWT tokens (login)
- ✅ Logout with token revocation
- ✅ Add contacts to phonebook
- ✅ Search contacts by last name
- ✅ Protected endpoints with token verification
- ✅ Automatic interactive API documentation (Swagger UI)

## 🛠️ Installation and Setup

### Prerequisites

- Docker Desktop
- Docker Compose
- Git

### Quick Start

```bash
# 1. Clone the repository
git clone <your-repo-url>
cd phonebook-auth

# 2. Make sure .env file exists (already included in project)

# 3. Start containers
docker-compose up -d --build

# 4. Check container status
docker-compose ps

# 5. Wait 5-10 seconds for PostgreSQL initialization
```

### Access Services

| Service | URL | Description |
|---------|-----|-------------|
| **API** | http://localhost:8000 | Main API |
| **Swagger UI** | http://localhost:8000/docs | Interactive API documentation |
| **ReDoc** | http://localhost:8000/redoc | Alternative documentation |
| **Adminer** | http://localhost:8080 | PostgreSQL web interface |

## 📖 API Documentation (Swagger)

FastAPI automatically generates interactive documentation:

### Swagger UI (http://localhost:8000/docs)
- 🎨 Modern interface for API testing
- 🔐 Built-in authorization (click "Authorize" button)
- 🧪 Send requests directly from browser
- 📝 Automatic request and response validation

### How to Use Swagger:

1. Open http://localhost:8000/docs
2. Find the `/auth/login` endpoint
3. Click "Try it out"
4. Enter login credentials:
   ```json
   {
     "username": "testuser",
     "password": "testpass"
   }
   ```
5. Click "Execute"
6. Copy the `access_token` from response
7. Click the "Authorize" button (lock icon at top)
8. Paste token in format: `Bearer <your_token>`
9. Now you can test protected endpoints!

## 📚 API Endpoints

### 🔐 Authentication (`/auth`)

#### POST `/auth/signup` - Register new user
```json
{
  "username": "newuser",
  "password": "securepassword123"
}
```
**Response:**
```json
{
  "message": "Signup successful"
}
```

#### POST `/auth/login` - Login and get tokens
```json
{
  "username": "newuser",
  "password": "securepassword123"
}
```
**Response:**
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

#### POST `/auth/logout` - Logout
**Header:** `Authorization: Bearer <access_token>`

**Response:**
```json
{
  "message": "Logout successful"
}
```

### 👥 Contact Management (`/users`)

#### POST `/users/add-user/` - Add new contact
**Requires authentication!**

**Header:** `Authorization: Bearer <access_token>`

```json
{
  "firstname": "John",
  "lastname": "Doe",
  "phone_number": "1234567890",
  "age": 30
}
```

**Response:**
```json
{
  "firstname": "John",
  "lastname": "Doe",
  "phone_number": "1234567890",
  "age": 30
}
```

#### GET `/users/get-user/?lastname=Doe` - Find contact by last name

**Response:**
```json
{
  "firstname": "John",
  "lastname": "Doe",
  "phone_number": "1234567890",
  "age": 30
}
```

## 🧪 Testing

The project includes automated tests using pytest.

### Run all tests:
```bash
docker exec -it phonebook-api pytest tests/ -v -s --disable-warnings
```

### Run specific test:
```bash
docker exec -it phonebook-api pytest tests/test_phonebook.py -v -s --disable-warnings
```

### Example test output:
```
======================================================================
🧪 PHONEBOOK API TESTING START
======================================================================

📝 STEP 1: User authentication
   Username: phonebook_test
   ✅ Authentication successful!
   🔑 Access Token: eyJ0eXAiOiJKV1QiLCJhbGc...

📝 STEP 2: Adding contact to phonebook
   Contact data:
      First name: Alice
      Last name: Smith
      Phone: 1234567890
      Age: 30
   ✅ Contact successfully added!

📝 STEP 3: Search contact by last name 'Smith'
   ✅ Contact found!
   📋 Search result:
      First name: Alice
      Last name: Smith

🎉 ALL TESTS PASSED SUCCESSFULLY!
```

### Test Configuration:
Pytest settings are in `pyproject.toml`:
```toml
[tool.pytest.ini_options]
pythonpath = ["."]
testpaths = ["tests"]
filterwarnings = ["ignore::DeprecationWarning", "ignore::PendingDeprecationWarning"]
```

## 📊 Project Structure

```
phonebook-auth/
├── app/
│   ├── __init__.py
│   ├── auth.py              # JWT and password hashing (bcrypt)
│   ├── config.py            # Application settings (Pydantic)
│   ├── crud.py              # CRUD database operations
│   ├── database.py          # PostgreSQL connection
│   ├── main.py              # Main FastAPI application file
│   ├── models.py            # SQLAlchemy table models
│   ├── schemas.py           # Pydantic validation schemas
│   └── routers/
│       ├── __init__.py
│       ├── auth_router.py   # Authentication endpoints
│       └── users_router.py  # Contact management endpoints
├── tests/
│   ├── __init__.py
│   ├── conftest.py          # Pytest configuration
│   ├── test_add_user.py
│   ├── test_get_user.py
│   ├── test_logout.py
│   └── test_phonebook.py    # Full integration test
├── .env                     # Environment variables
├── .gitignore               # Git exclusions
├── docker-compose.yml       # Docker Compose configuration
├── Dockerfile               # Application Docker image
├── pyproject.toml           # Project and pytest configuration
├── requirements.txt         # Python dependencies
└── README.md                # Project documentation
```

## 🔧 Development

### View Logs

```bash
# All logs
docker-compose logs

# API logs only
docker-compose logs api

# Follow logs in real-time
docker-compose logs -f api
```

### Database Access

#### Via Adminer (web interface):
URL: http://localhost:8080
- **System:** PostgreSQL
- **Server:** db
- **Username:** phonebook_user
- **Password:** StrongPass123
- **Database:** phonebook

#### Via command line:
```bash
docker exec -it phonebook-db psql -U phonebook_user -d phonebook
```

### Restart Containers

```bash
# Restart with rebuild
docker-compose down
docker-compose up -d --build

# Restart without rebuild
docker-compose restart
```

### Stop Project

```bash
# Stop containers
docker-compose down

# Stop and remove all data (including database)
docker-compose down -v
```

## 🔒 Security

- 🔐 Passwords hashed using **bcrypt** (72 bytes max)
- 🎫 JWT tokens with limited lifetime:
  - Access token: **20 minutes**
  - Refresh token: **30 days**
- 🚫 **Blacklist** mechanism for revoked tokens
- ✅ SQL injection protection via SQLAlchemy ORM
- 🔑 JWT secret key stored in environment variables

## ⚙️ Environment Variables (.env)

```env
# PostgreSQL
POSTGRES_USER=phonebook_user
POSTGRES_PASSWORD=StrongPass123
POSTGRES_DB=phonebook
POSTGRES_HOST=db
POSTGRES_PORT=5432

# Database URL
DATABASE_URL=postgresql+psycopg://phonebook_user:StrongPass123@db:5432/phonebook

# JWT Settings
JWT_SECRET=SuperSecretJWTKey
ACCESS_TOKEN_EXPIRE_MINUTES=20
REFRESH_TOKEN_EXPIRE_DAYS=30
```

⚠️ **Important:** Use strong passwords and random secret keys in production!

## 🐛 Troubleshooting

### Problem: Container won't start
```bash
# Check logs
docker-compose logs api

# Check status
docker-compose ps
```

### Problem: Tests failing
```bash
# Enter container
docker exec -it phonebook-api bash

# Check structure
ls -la app/
ls -la tests/

# Run tests manually
pytest tests/test_phonebook.py -v -s
```

### Problem: Database connection error
```bash
# Check if PostgreSQL is running
docker-compose ps db

# Restart database
docker-compose restart db

# Wait 10 seconds and retry
```

## 📝 TODO / Future Improvements

- [ ] Add update contacts endpoint (PUT/PATCH)
- [ ] Add delete contacts endpoint (DELETE)
- [ ] Implement refresh token endpoint
- [ ] Add pagination for contact list
- [ ] Add search by multiple parameters
- [ ] Phone number validation (regex)
- [ ] Redis for token blacklist storage
- [ ] Rate limiting
- [ ] User action logging
- [ ] Docker multi-stage builds for optimization
- [ ] Database migrations (Alembic)
- [ ] Integration tests with coverage report
- [ ] CI/CD Pipelines
- 
## 🤝 Contributing

This project was created for educational purposes as a portfolio piece.

If you have suggestions for improvement:
1. Fork the repository
2. Create a branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

MIT License - free to use for any purpose.

## 👤 Author

**Yerlan** - Portfolio Project

📧 Email: your.email@example.com  
💼 LinkedIn: [yerlanqanatuly](https://www.linkedin.com/in/yerlanqanatuly/)  
🐙 GitHub: [Agatay38](https://github.com/Agatay38)

---

⭐ If you like this project, please give it a star on GitHub!