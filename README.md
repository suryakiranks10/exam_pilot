# Exam Pilot – Examination Management Backend

A backend application for managing examinations, assessments, questions, student submissions, and AI-assisted answer evaluation using Django REST Framework and Google's Gemini API.

## Overview

Exam Pilot is a role-based examination management system developed as part of my Python Full Stack training at Luminar Technolab.

The application provides separate workflows for trainers and students. Trainers can create and manage assessments and questions, while students can participate in assessments and submit their answers.

The project also integrates Google's Gemini API to assist trainers in evaluating student answers by generating marks and feedback based on the expected answer.

## Key Features

- **Custom User Management:** Separate trainer and student roles using a custom Django user model.
- **Authentication:** Token-based authentication using Django REST Framework.
- **Role-Based Permissions:** Restricts API access based on user roles and ownership.
- **Profile Management:** Separate trainer and student profiles.
- **Assessment Management:** Trainers can create, retrieve, update and delete assessments.
- **Question Management:** Create and manage questions associated with assessments.
- **Submission Management:** Students can start assessments and submit their completed submissions.
- **Answer Management:** Students can submit answers, while trainers can view submitted answers.
- **Gemini AI Integration:** AI-assisted answer evaluation that generates marks and feedback.
- **API Testing:** API endpoints tested using Postman.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Backend framework |
| Django REST Framework | REST API development |
| SQLite | Database |
| Google Gemini API | AI-assisted answer evaluation |
| Postman | API testing |
| Git & GitHub | Version control |

## Application Workflow

### 1. Trainer Workflow

1. Trainer registers an account.
2. Trainer obtains an authentication token.
3. Trainer manages their profile.
4. Trainer creates an assessment.
5. Trainer adds questions with expected answers and maximum marks.
6. Trainer views completed student submissions.
7. Trainer triggers AI-assisted answer evaluation.

### 2. Student Workflow

1. Student registers an account.
2. Student obtains an authentication token.
3. Student manages their profile.
4. Student starts an available assessment.
5. Student submits answers for the questions.
6. Student completes the submission.

### 3. AI Evaluation Workflow

1. Trainer triggers the answer evaluation endpoint.
2. The application sends the question, expected answer, student answer and maximum marks to Google's Gemini API.
3. Gemini generates a suggested mark and remark in JSON format.
4. The application validates the returned mark.
5. The evaluation is saved in the database.

**Note:** AI evaluation is initiated by the trainer and is intended to assist the evaluation process.

## Project Structure

```text
exam_pilot/
│
├── accounts/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── permissions.py
│
├── assessment_management/
│
├── question_management/
│
├── submissions_management/
│
├── answer_management/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── services.py
│
├── exam_pilot_backend/
│   ├── settings.py
│   └── urls.py
│
├── manage.py
└── .gitignore
```

## API Overview

| Module | Endpoint | Method |
|---|---|---|
| Trainer Signup | `/trainer/signup/` | POST |
| Student Signup | `/student/signup/` | POST |
| Authentication | `/token/` | POST |
| Trainer Profile | `/trainer/profile/` | GET, PUT |
| Student Profile | `/student/profile/` | GET, PUT |
| Assessment | `/trainer/assesment/` | GET, POST |
| Assessment Details | `/trainer/assesment/{id}/` | GET, PUT, DELETE |
| Create Question | `/assesment/{id}/question/` | POST |
| Question Details | `/question/{id}/` | GET, PUT, DELETE |
| Student Submissions | `/assesment/{id}/submission/` | GET, POST |
| Submit Answer | `/submission/{submission_id}/question/{question_id}/answer/` | POST |
| List Answers | `/submission/{submission_id}/answers/` | GET |
| Evaluate Answer | `/answer/{id}/evaluate/` | PUT |
| Complete Submission | `/submission/{id}/submit/` | PATCH |

All protected endpoints require token authentication.

## Getting Started

### Prerequisites

- Python
- pip
- Git
- Google Gemini API key

### 1. Clone the repository

```bash
git clone https://github.com/suryakiranks10/exam_pilot.git
```

### 2. Navigate to the project directory

```bash
cd exam_pilot
```

### 3. Create a virtual environment

```bash
python -m venv exam_env
```

Activate the environment:

**Windows:**

```bash
exam_env\Scripts\activate
```

**Linux / macOS:**

```bash
source exam_env/bin/activate
```

### 4. Install dependencies

```bash
pip install django djangorestframework django-cors-headers python-dotenv google-genai
```

### 5. Configure environment variables

Create a `.env` file in the project root and add:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Keep your API key private. Never commit your `.env` file to GitHub.

### 6. Apply database migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Run the development server

```bash
python manage.py runserver
```

The application will be available at:

```text
http://127.0.0.1:8000/
```

## API Testing

Postman was used to test the REST API endpoints, including:

- User registration and authentication.
- Trainer and student profile management.
- Assessment and question operations.
- Student submissions and answer creation.
- Answer listing and AI-assisted evaluation.

## Learning Outcomes

Through this project, I gained practical experience in:

- Developing REST APIs using Django REST Framework.
- Implementing token-based authentication and permissions.
- Working with Django ORM and related database models.
- Managing role-based application workflows.
- Testing APIs using Postman.
- Integrating an external AI service using the Gemini API.
- Managing project code using Git and GitHub.

## Project Information

**Project:** Exam Pilot – Examination Management Backend

**Training:** Python Full Stack Development

**Institute:** Luminar Technolab

**Repository:** https://github.com/suryakiranks10/exam_pilot

---

Developed as a practical learning project to strengthen my Python backend development skills.
