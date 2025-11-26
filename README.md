 🌐 Internship Management System

A Django-based web platform to manage internships — including registration, applications, tutorials, certificate generation, and admin dashboard.

---

## 🎯 Features

### 👨‍🎓 Student Features

✔ Register/Login using secure authentication
✔ Apply for internships (Upload Resume, Project Idea)
✔ Track application status (Pending/Approved/Rejected)
✔ Access tutorials, projects, and contact page
✔ Download Internship Completion Certificate
✔ Certificate has QR Code for authenticity verification

---

### 🛠 Admin Features

✔ Manage internship applications
✔ Approve/Reject applications
✔ Generate internship certificates with QR code
✔ View messages from contact form
✔ Manage tutorials and content

## 🗂 Project Structure

```
InternshipManagementSystem/
│
├── accounts/               # User registration, login, dashboard
├── applications/           # Internship application management
├── certificates/           # Certificate generation with QR
├── static/                 # CSS, JS, Images
├── templates/              # HTML Templates
├── media/                  # Uploaded resumes, certificates
├── manage.py
└── requirements.txt
```

---

## ⚙️ Tech Stack

| Technology    | Description                 |
| ------------- | --------------------------- |
| Django        | Backend Framework           |
| SQLite        | Default database            |
| HTML, CSS     | Frontend Styling            |
| Python QRCode | Certificate QR Verification |
| GitHub        | Version Control             |

---

## 🚀 Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Sirilalitha28/staxtech2.git
cd staxtech2
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate  # Mac/Linux
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Run Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5️⃣ Start Django Server

```bash
python manage.py runserver
```

### 6️⃣ Create Superuser (Admin Panel)

```bash
python manage.py createsuperuser
```

Now open 👇
👉 [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

---

## 👉 Certificate QR Verification Flow

1️⃣ Admin approves application
2️⃣ Certificate generated automatically with QR Code
3️⃣ QR Code contains verification URL
4️⃣ Anyone can verify authenticity by scanning QR

---

## ✨ Future Enhancements

🔹 Internship Progress Tracking
🔹 Email Notifications for Approval/Rejection
🔹 Student Profile & Resume Builder
🔹 Admin Analytics Dashboard

---

## 🤝 Contributing

Pull requests are welcome!
For major changes, please open an issue first to discuss.

---

## 📄 License

📝 MIT License — Free to use and modify

---

## 📬 Contact

📧 Email: **[sirilalitha28@gmail.com](mailto:sirilalitha28@gmail.com)**
💼 GitHub: **Sirilalitha28**
