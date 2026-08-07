# 🚀 WaveCall Backend

A **FastAPI** backend for the **WaveCall** application, providing secure authentication, real-time WebSocket communication, user management, and audio/video call signaling.

---

## ✨ Features

* 🔐 User Authentication
* 🎫 JWT Access & Refresh Tokens
* 🔒 Secure Password Hashing
* 👤 User Registration & Login
* 📡 WebSocket-based Real-Time Communication
* 📞 Audio & Video Call Signaling
* 📜 Call History Management
* 🗄️ PostgreSQL Database Integration
* ⚡ SQLAlchemy ORM
* ✅ Pydantic Data Validation
* 📂 Modular Project Structure

---

## 🛠️ Tech Stack

* Python 3.13
* FastAPI
* PostgreSQL
* SQLAlchemy
* Pydantic
* WebSockets
* JWT Authentication
* Passlib (bcrypt)
* Uvicorn

---

## 📂 Project Structure

```text
videocall/
│
├── app/
│   ├── repository/
│   ├── routers/
│   ├── websocket/
│   ├── database.py
│   ├── hashing.py
│   ├── models.py
│   ├── schemas.py
│   ├── token.py
│   └── ...
│
├── main.py
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/sujalpandey28/wavecall_backend.git
```

### Navigate to the project

```bash
cd wavecall_backend
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

The application requires the following environment variables:

| Variable | Description |
|----------|-------------|
| `DB_HOST` | PostgreSQL database host |
| `DB_PORT` | PostgreSQL database port |
| `DB_USER` | PostgreSQL username |
| `DB_PASSWORD` | PostgreSQL password |
| `DB_DATABASE` | PostgreSQL database name |
| `SECRET_KEY` | Secret key used for JWT generation |
```

---

## ▶️ Running the Server

Start the development server:

```bash
uvicorn videocall.main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

### API Documentation

**Swagger UI**

```
http://127.0.0.1:8000/docs
```

**ReDoc**

```
http://127.0.0.1:8000/redoc
```

---

## 📡 API Modules

* Authentication
* User Management
* Call Management
* WebSocket Communication

---

## 🔒 Authentication

WaveCall uses **JWT (JSON Web Token)** authentication.

Include the access token in your requests:

```http
Authorization: Bearer <access_token>
```

---

## 📞 Real-Time Communication

WebSockets are used for:

* Online Presence
* Call Requests
* Call Accept/Reject
* Real-Time Signaling
* Connection Management

---

## 🗄️ Database

* PostgreSQL
* SQLAlchemy ORM
* Relational Database Models

---

## 📦 Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push your branch.
5. Open a Pull Request.

---

## 👨‍💻 Author

**Sujal Pandey**

Flutter Developer | FastAPI Backend Developer

GitHub: https://github.com/sujalpandey28
