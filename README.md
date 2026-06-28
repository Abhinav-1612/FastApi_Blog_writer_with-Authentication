# 📝 FastAPI Blog Writer with Authentication

A full-stack blog application with a **FastAPI** backend and a **React** frontend. Users can sign up, log in, and perform full CRUD operations on blog posts — all secured with **JWT-based authentication**.

---

## 🚀 Tech Stack

### Backend
| Technology | Purpose |
|---|---|
| **FastAPI** | REST API framework |
| **SQLAlchemy** | ORM for database interaction |
| **SQLite** | Lightweight relational database |
| **Pydantic** | Request/response data validation via schemas |
| **python-jose** | JWT token creation & verification |
| **Werkzeug** | Password hashing (bcrypt) |
| **Uvicorn** | ASGI server to run FastAPI |

### Frontend
| Technology | Purpose |
|---|---|
| **React** | UI library for building the frontend |
| **JavaScript (ES6+)** | Frontend logic |
| **Fetch API** | HTTP calls to the FastAPI backend |

---

## 📁 Project Structure

```
fastapi_blog/
│
├── main.py              # Entry point — registers routers & middleware
├── auth.py              # Signup & Login endpoints
├── models.py            # SQLAlchemy ORM models (User, Post)
├── schemas.py           # Pydantic schemas for validation
├── database.py          # DB engine, session, and Base
├── utils.py             # JWT token creation & get_current_user dependency
├── requirements.txt     # Python dependencies
│
├── routers/
│   ├── posts.py         # CRUD endpoints for blog posts
│   └── users.py         # User-related endpoints
│
└── frontend/            # React frontend
    ├── public/
    └── src/
        ├── App.js
        ├── components/
        └── pages/
```

---

## ⚙️ Backend Features

### 🔐 Authentication (`auth.py`)
- **POST `/signup`** — Register a new user; email uniqueness enforced; password hashed before storing
- **POST `/login`** — Verify credentials; returns a **JWT Bearer token** on success

### 📋 Blog Posts (`routers/posts.py`)
- **POST `/posts/`** — Create a new post *(JWT required)*
- **GET `/posts/`** — Fetch all posts with author info (uses SQLAlchemy ORM relationship)
- **PUT `/posts/{id}`** — Update a post *(JWT required + owner-only check)*
- **DELETE `/posts/{id}`** — Delete a post *(JWT required + owner-only check)*

### 🛡️ Security (`utils.py`)
- JWT tokens signed with **HS256** algorithm
- `get_current_user()` dependency injected into all protected routes
- Token decoded on every protected request to identify the logged-in user

### 🗄️ Database (`database.py` + `models.py`)
- SQLite database (`blog.db`) managed via SQLAlchemy
- **User** model: `id`, `username`, `email`, `password`
- **Post** model: `id`, `title`, `content`, `user_id` (FK → users)
- **One-to-many** relationship: one user → many posts

### ✅ Data Validation (`schemas.py`)
- `UserCreate` — signup input validation
- `UserLogin` — login input validation
- `UserOut` — safe user response (no password exposed)
- `PostCreate` — post creation input
- `PostOut` — post response including `author` name and `author_id`

---

## 🔄 Request Flow

### Signup
```
React → POST /signup → schemas.py (validate) → auth.py
     → Check email duplicate → Hash password → Save to SQLite → Return User
```

### Login
```
React → POST /login → Validate credentials → utils.py
     → Create JWT Token → Return token → React stores token
```

### Create / Update / Delete Post
```
React (Authorization: Bearer <token>) → posts.py
     → get_current_user() → Decode JWT → Fetch user from DB
     → Ownership check → Perform action → Commit → Return result
```

---

## 🏃 Running Locally

### Backend

```bash
# 1. Create and activate virtual environment
python -m venv venv
venv\Scripts\activate       # Windows
# source venv/bin/activate  # Mac/Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Start the server
uvicorn main:app --reload
```

API will be live at: **http://127.0.0.1:8000**  
Swagger docs at: **http://127.0.0.1:8000/docs**

### Frontend

```bash
cd frontend
npm install
npm start
```

Frontend will be live at: **http://localhost:3000**

---

## 📬 API Endpoints Summary

| Method | Endpoint | Auth Required | Description |
|--------|----------|---------------|-------------|
| POST | `/signup` | ❌ | Register new user |
| POST | `/login` | ❌ | Login & get JWT token |
| GET | `/posts/` | ❌ | Get all blog posts |
| POST | `/posts/` | ✅ | Create a new post |
| PUT | `/posts/{id}` | ✅ | Update your post |
| DELETE | `/posts/{id}` | ✅ | Delete your post |

---

## 🧪 Testing the API

You can test all endpoints directly via the built-in **Swagger UI**:

```
http://127.0.0.1:8000/docs
```

Or use **Postman** / **Thunder Client** with:
- `POST /login` → copy the `access_token`
- Add header: `Authorization: Bearer <your_token>` for protected routes

---

## 👨‍💻 Author

**Abhinav Singh**  
[GitHub](https://github.com/Abhinav-1612)
