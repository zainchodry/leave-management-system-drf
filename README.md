# 🏢 HR Leave Management System (Django REST Framework + JWT)

A role-based **Leave Management System** built with **Django REST Framework (DRF)** and **JWT Authentication**.  
Employees can request leave, and Managers can approve/reject requests.  

---

## 🚀 Features
- User registration & JWT authentication (Employee, Manager roles)
- Employees can request leave
- Managers can view pending requests & approve/reject them
- Role-based permissions
- RESTful APIs (ready for Postman testing)
- Extensible design for Attendance, Payroll, Notifications, etc.

---

## 📦 Tech Stack
- **Backend:** Django 3.x / 4.x, Django REST Framework
- **Authentication:** JWT (using `djangorestframework-simplejwt`)
- **Database:** SQLite (can be replaced with PostgreSQL/MySQL)
- **Others:** Django ORM, Django Signals (for future email notifications)

---

## 📂 Project Structure
```
Leave_management_system_drf/
│── accounts/        # User authentication & roles
│── leave/           # Leave request & approval system
│── manage.py
│── requirements.txt
│── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/zainchodry/leave-management-system-drf.git
cd leave-management-system-drf
```

### 2. Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Apply Migrations
```bash
python manage.py migrate
```

### 5. Create Superuser
```bash
python manage.py createsuperuser
```

### 6. Run Development Server
```bash
python manage.py runserver
```

Now visit: [http://127.0.0.1:8000](http://127.0.0.1:8000)

---

## 🔑 API Endpoints

### Accounts (`/api/accounts/`)
- `POST /register/` → Register user (Employee/Manager)
- `POST /login/` → Login with email & password → JWT tokens
- `GET /me/` → Get logged-in user profile

### Leave (`/api/leaves/`)
- `POST /` → Employee creates leave request
- `GET /` → Employee sees own requests / Manager sees pending requests
- `POST /{id}/approve/` → Manager approves request
- `POST /{id}/reject/` → Manager rejects request

---

## 🧪 Testing with Postman
1. Register a Manager & Employee using `/register/`
2. Login with `/login/` → copy `access` token
3. Set `Authorization: Bearer <token>` in Postman
4. Test `/api/leaves/` endpoints

---

## 📌 Next Features (coming soon)
- 📧 Email notifications (when leave requested/approved/rejected)
- 🕒 Attendance & Payroll modules
- 📊 Admin dashboard

---

## 👨‍💻 Author
Developed by **Enigmatix** 🚀