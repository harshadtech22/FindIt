# 🔍 FindIt – Community Lost & Found Platform

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)

## 📌 Project Overview

FindIt is a community-based Lost and Found web application
developed using Python and Django.

The platform allows users to report lost or found belongings,
search available listings, submit claims and manage item
recovery through a centralized system.

## 🎯 Project Objectives

- Provide a centralized lost and found platform.
- Simplify item reporting and searching.
- Support secure user authentication.
- Provide a structured claim management system.
- Improve communication within communities.

## ✨ Key Features

- User registration and authentication.
- Lost and found item reporting.
- Image uploading.
- Search and category filtering.
- Personalized user dashboard.
- Edit and delete item reports.
- Claim submission and management.
- Claim approval and rejection.
- Django administration panel.
- Responsive user interface.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| HTML5 | Website structure |
| CSS3 | User interface design |
| SQLite | Database management |
| Pillow | Image processing |
| Git & GitHub | Version control |

## 🏗️ System Architecture

```mermaid
flowchart LR
    A[User Browser] --> B[Django URL Routing]
    B --> C[Django Views]
    C --> D[Django Models]
    D --> E[(SQLite Database)]
    C --> F[HTML Templates]
    F --> A
```

## 📂 Project Structure

```text
FindIt/
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── items/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── admin.py
│   └── tests.py
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── registration/
│   └── items/
├── static/
│   └── css/
│       └── style.css
├── manage.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/harshadtech22/FindIt.git
cd FindIt
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment (Windows PowerShell)

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Apply database migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create an administrator account

```bash
python manage.py createsuperuser
```

### 7. Run the development server

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## 🧪 Testing

```bash
python manage.py check
python manage.py test
```

## 🔐 Security Features

- Django password hashing.
- CSRF protection.
- Authentication-based access control.
- Ownership verification for report management.
- Image upload validation.

## 🚀 Future Enhancements

- AI-based lost and found item matching.
- Image recognition using machine learning.
- Email and real-time notifications.
- Location-based searching.
- Private messaging system.
- Cloud deployment.
- Mobile application integration.

## 📋 Project Management

Track development tasks, improvements and issues:

[FindIt Project Board](https://github.com/users/harshadtech22/projects/2)

## 👨‍💻 Developer

**Harshad Prasad**

- BE Computer Science Engineering – AI & ML
- Aspiring AI/ML Engineer
- Passionate about Python and web development.

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github)](https://github.com/harshadtech22)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin)](https://www.linkedin.com/in/harshad-prasad-a27791305/)

## 🤝 Contributions

Suggestions, feature requests and contributions are welcome.
Open an issue or submit a pull request.

---

⭐ If you find this project useful, consider starring the repository.
