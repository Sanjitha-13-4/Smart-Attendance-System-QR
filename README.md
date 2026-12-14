# QR Attendance Pro (2026)

A modern Glassmorphism full-stack web application built with Python and Flask to automate student attendance tracking using dynamically generated UUID-based QR codes.

## 🚀 Features
- **Modern Glassmorphism UI:** Responsive interface with animated particles and interactive dashboards.
- **Role-Based Access Control:** Dedicated portals and navigation for Admin, Teacher, and Student roles.
- **Dynamic UUID QR Codes:** Unique QR code generation for each user using Python qrcode and uuid.
- **Automated SQLite Storage:** Seamless database management with Flask-SQLAlchemy and IST timestamp tracking.

## 🛠️ Tech Stack
- **Backend:** Python, Flask, Flask-SQLAlchemy
- **Database:** SQLite
- **Libraries:** qrcode, uuid, Pillow
- **Frontend:** HTML5, CSS3 (Glassmorphism), Font Awesome

## How to Run Locally
1. Install the required packages: `pip install -r requirements.txt`
2. Run the application: `python qr_attendance.py`
3. Open your browser and visit `http://127.0.0.1:5000` (Default Admin login: `admin` / `admin123`).
