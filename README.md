# UAS JWT Flask API

UAS JWT Flask API adalah REST API sederhana berbasis Flask yang menerapkan autentikasi token JWT untuk melindungi endpoint tertentu.

## Fitur

- Register user dengan password hash.
- Login dan generate JWT.
- Endpoint publik dan endpoint protected.
- CRUD data user sederhana.
- SQLite sebagai database lokal.

## Teknologi

- Python
- Flask
- Flask-RESTful
- Flask-SQLAlchemy
- Flask-CORS
- PyJWT
- SQLite

## Endpoint Utama

```text
GET    /
GET    /api/dashboard?token=<jwt>
POST   /api/login
GET    /api/user?token=<jwt>
POST   /api/user
PUT    /api/user/<id>?token=<jwt>
DELETE /api/user/<id>?token=<jwt>
```

## Cara Menjalankan

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

## Catatan

Database lokal `db.sqlite` tidak perlu di-commit. Jalankan aplikasi untuk membuat database baru secara lokal.

## Deskripsi GitHub

REST API Flask dengan autentikasi JWT, password hashing, CRUD user, dan SQLite.
