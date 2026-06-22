# Flask User Registration System with MySQL  

## 📌 Overview  
This project is a simple **Flask web application** with a frontend registration form and a backend that connects to a **MySQL database**.  
Users can register by entering their details (Name, Email, Password, Phone), and the backend stores this information securely in the database.  
It demonstrates form handling, database integration, and basic error handling.  

---

## ⚙️ Features  
- **Frontend (HTML Form)**: `register.html` with input fields for name, email, password, and phone.  
- **Backend (Flask App)**: Handles form submissions, inserts data into MySQL, and returns success/error messages.  
- **Database Integration**: Uses `mysql-connector-python` to connect with MySQL (`profiledb`).  
- **Error Handling**: Displays clear feedback if registration fails (e.g., duplicate email).  

---

## 🛠️ Tech Stack  
- **Frontend**: HTML (Jinja2 templates)  
- **Backend**: Flask (Python)  
- **Database**: MySQL  
- **Connector**: mysql-connector-python  

---

## 📂 Project Structure  
flask-registration-app/
├── app.py                # Flask backend code
├── templates/
│   └── register.html     # Registration form
├── requirements.txt      # Dependencies
└── schema.sql            # Database schema

 ## 🗄️ Database Schema  
```sql
CREATE DATABASE profiledb;
USE profiledb;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    password VARCHAR(100),
    phone VARCHAR(15)
);
