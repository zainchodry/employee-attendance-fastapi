👨‍💼 Employee Attendance System (FastAPI)
A complete Employee Attendance Management System built with FastAPI. It handles employee check-in/out, JWT-based authentication, and monthly attendance reporting.
This project is designed for intermediate developers to strengthen backend logic and learn real-world API-driven development.
🚀 Features
✅ User Registration and Login (JWT Authentication)
✅ Role-Based Access Control (Admin / Employee)
✅ Employee Check-In and Check-Out System
✅ Monthly Attendance Reports for Admins
✅ SQLite Database (easily switchable to PostgreSQL/MySQL)
✅ Organized Project Structure and Postman APIs
🧠 Learning Objectives
• FastAPI fundamentals with dependency injection
• SQLAlchemy ORM (models, relationships, sessions)
• JWT Authentication & Role-based access control
• DateTime handling (check-in/out logic)
• Reporting and query filtering by date
• REST API design best practices
⚙️ Installation & Setup
Clone the Repository: git clone https://github.com/zainchodry/employee-attendance-fastapi.git
Create a Virtual Environment: python -m venv venv && source venv/bin/activate
Install Dependencies: pip install -r requirements.txt
Run the Server: uvicorn app.main:app --reload
Open in Browser: http://127.0.0.1:8000/docs
🧩 API Endpoints
🔐 Authentication
POST /auth/register → Register new user
POST /auth/login → Login & get JWT token
🕒 Attendance
POST /attendance/checkin → Employee checks in
POST /attendance/checkout → Employee checks out
📅 Reports (Admin only)
GET /reports/monthly/{employee_id} → Monthly attendance report
🧾 Database
To make a user admin: UPDATE users SET role = 'admin' WHERE username = 'john';
🧠 Future Enhancements
• Add Admin CRUD APIs
• Generate PDF attendance reports
• Send attendance summary emails
• Implement biometric or QR check-in
🧑‍💻 Author
Zain Choudry (enigmatix)