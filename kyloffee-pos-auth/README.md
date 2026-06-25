# Kyloffee POS Auth

Tahap awal website POS **Kyloffee** berupa sistem autentikasi Register dan Login untuk role Owner dan Staff.

## Tech Stack

- Frontend: HTML, CSS, JavaScript vanilla
- Backend: Python Flask
- Database: SQLite
- Password hashing: `werkzeug.security`

## Struktur Project

```text
kyloffee-pos-auth/
├── app.py
├── requirements.txt
├── database.db
├── README.md
├── templates/
│   ├── base.html
│   ├── opening.html
│   ├── login.html
│   ├── register_owner.html
│   ├── register_staff.html
│   └── dashboard_placeholder.html
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── script.js
│   └── assets/
│       └── logo-coffee.png
```

## Cara Menjalankan Project

1. Masuk ke folder project:

```bash
cd kyloffee-pos-auth
```

2. Install dependency:

```bash
pip install -r requirements.txt
```

3. Jalankan aplikasi:

```bash
python app.py
```

4. Buka URL lokal:

```text
http://127.0.0.1:5000
```

## Akun

Akun dibuat lewat halaman register:

- Owner: buka `/register/owner`
- Staff: buka `/register/staff`

Kode undangan staff sementara:

```text
KYLOFFEE-STAFF
```

## Catatan Pengembangan

Project ini sengaja hanya berisi autentikasi dan dashboard placeholder. Struktur route, session, role, dan database sudah disiapkan agar nanti mudah ditambah:

- Dashboard Owner
- Dashboard Staff
- Menu management
- Financial reports
- Inventory
- Fitur POS
