# inventory_management_api
backend/
│
├── venv/
│
├── alembic/
│   ├── versions/
│   ├── env.py
│   └── script.py.mako
│
├── app/
│   │
│   ├── main.py
│   │
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   └── database.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── category.py
│   │   ├── product.py
│   │   ├── customer.py
│   │   ├── sale.py
│   │   └── sale_item.py
│   │
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── category.py
│   │   ├── product.py
│   │   ├── customer.py
│   │   ├── sale.py
│   │   └── sale_item.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── category.py
│   │   ├── product.py
│   │   ├── customer.py
│   │   └── sale.py
│   │
│   └── api/
│       ├── __init__.py
│       │
│       └── v1/
│           ├── __init__.py
│           │
│           └── endpoints/
│               ├── __init__.py
│               ├── category.py
│               ├── product.py
│               ├── customer.py
│               └── sale.py
│
├── .env
├── .env.example
├── .gitignore
├── alembic.ini
├── requirements.txt
└── README.md