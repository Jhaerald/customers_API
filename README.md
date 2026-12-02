# Customers API
Simple API for customer info using FastAPI, SQLAlchemy and MySQL.

## Features
- GET all customers
- GET one customer by ID
- 404 if customer not found

## Tech Stack
Python, FastAPI, SQLAlchemy, Pydantic, MySQL, Uvicorn

## Files
main.py - endpoints
models.py - Customer model
schemas.py - CustomerOut schema
database.py - DB connection

## Setup
1. Create venv:
python -m venv venv
venv\Scripts\activate

2. Install:
pip install -r requirements.txt

3. Create .env file:
DB_PASSWORD=your_mysql_password

4. Create table:
python models.py

5. Insert sample data in Workbench:
USE customer_db;
INSERT INTO customers (name, email, phone, city) VALUES
('Ada','ada@example.com','08012345678','Lagos'),
('Tunde','tunde@example.com','08087654321','Abuja'),
('Chiamaka','chiamaka@example.com','08123456789','Enugu'),
('Emeka','emeka@example.com','09012345678','Onitsha'),
('Fatima','fatima@example.com','07012345678','Kano');

6. Run:
uvicorn main:app --reload

Open: http://127.0.0.1:8000/docs

## Endpoints
GET /customers - get all customers
GET /customers/{customer_id} - get one customer

## Example
GET /customers/1 returns:
{"id":1,"name":"Ada","email":"ada@example.com","phone":"08012345678","city":"Lagos"}

GET /customers/999 returns 404:
{"detail":"Customer not found"}