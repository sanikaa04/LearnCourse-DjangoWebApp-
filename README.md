# LearnCourses

A Django-based web application designed as a demonstration of an educational platform. This project showcases core Django functionalities including dynamic content rendering, URL routing, and modular template inheritance.

## Description
LearnCourses is a web application that simulates an online learning environment. It allows users to browse available programming courses and view informational pages. The application leverages Django's MVT (Model-View-Template) architecture to serve dynamic pages.

## Key Features
- **Dynamic Home Page**: Displays real-time date and a list of available programming courses (Python, Java, C++, etc.).
- **Multi-Page Navigation**: Includes distinct views for Home, About, and Services pages.
- **Template Inheritance**: Utilizes a base `navbar.html` included across pages for consistent navigation.

## Tech Stack
- **Backend Framework**: Django
- **Language**: Python
- **Frontend**: HTML, CSS (Inline/Internal)

## Setup & Running

1.  Clone the repository:
    ```bash
    git clone <repository-url>
    ```
2.  Navigate to the project directory:
    ```bash
    cd myapp
    ```
3.  Run the server:
    ```bash
    python manage.py runserver
    ```
4.  Open your browser and visit:
    `http://127.0.0.1:8000/`
