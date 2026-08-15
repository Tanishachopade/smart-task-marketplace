# Smart Task Marketplace

An AI-powered task allocation platform that automatically predicts task category and difficulty, recommends the most suitable workers, and manages the complete task lifecycle from creation to completion.

---

# Problem Statement

In freelance and task-based marketplaces, manually categorizing tasks, estimating their difficulty, and selecting the most suitable worker is time-consuming and often inaccurate.

Clients may not know:

* Which category a task belongs to
* How difficult a task is
* Which worker is the best fit

The Smart Task Marketplace addresses these challenges using Machine Learning and a Recommendation Engine.

---

# Solution

The platform automates the entire workflow:

1. Client creates a task.
2. Machine Learning predicts task category.
3. Machine Learning predicts task difficulty.
4. Task is stored in PostgreSQL.
5. Recommendation engine ranks workers.
6. Best worker is assigned.
7. Task progress is tracked.
8. Task is marked as completed.

---

# Features

### Task Management

* Create Tasks
* View Tasks
* Task Status Tracking
* Task Assignment
* Task Completion

### Machine Learning

* Automatic Category Prediction
* Automatic Difficulty Prediction
* TF-IDF Text Vectorization
* Logistic Regression Classification

### Worker Management

* Add Workers
* View Workers
* Store Skills
* Store Experience
* Store Ratings

### Recommendation Engine

* Category Matching
* Skill Matching
* Experience-Based Ranking
* Rating-Based Ranking
* Top 3 Worker Recommendations

### Dashboard

* Total Tasks
* Pending Tasks
* Assigned Tasks
* Completed Tasks
* Total Workers

---

# System Architecture

Frontend (HTML/CSS/JavaScript)
↓
FastAPI Backend
↓
Service Layer
↓
ML Models + PostgreSQL
↓
Recommendation Engine

---

# Project Workflow

Client Creates Task
↓
Category Prediction Model
↓
Difficulty Prediction Model
↓
Store Task In Database
↓
Recommendation Engine
↓
Top 3 Worker Recommendations
↓
Assign Worker
↓
Task Completion
↓
Dashboard Analytics

---

# Machine Learning Pipeline

## Category Prediction

### Model

* Logistic Regression

### Feature Extraction

* TF-IDF Vectorizer

### Input

Build React Portfolio Website

### Output

Web Development

---

## Difficulty Prediction

### Model

* Logistic Regression

### Feature Extraction

* TF-IDF Vectorizer

### Input

Build Full Stack Marketplace Platform

### Output

Hard

---

# Recommendation Engine

The recommendation engine ranks workers using multiple factors.

### Scoring Factors

#### Category Match

If worker category matches task category:

+20 points

#### Skill Match

Workers receive additional score based on matching skills.

#### Experience

Higher experience contributes to ranking.

#### Rating

Higher rated workers receive higher scores.

#### Difficulty Matching

Workers better suited for the task difficulty receive additional weight.

---

# Database Design

## Tasks Table

| Column                | Description                    |
| --------------------- | ------------------------------ |
| id                    | Task ID                        |
| title                 | Task Title                     |
| category              | Predicted Category             |
| difficulty            | Predicted Difficulty           |
| status                | Pending / Assigned / Completed |
| assigned_worker_id    | Assigned Worker                |
| recommended_worker_id | Recommended Worker             |

---

## Workers Table

| Column     | Description         |
| ---------- | ------------------- |
| id         | Worker ID           |
| name       | Worker Name         |
| skills     | Worker Skills       |
| category   | Worker Category     |
| rating     | Worker Rating       |
| experience | Years of Experience |

---

# REST API Endpoints

## Tasks

### Create Task

POST /tasks

### Get All Tasks

GET /tasks

---

## Workers

### Add Worker

POST /workers

### Get Workers

GET /workers

---

## Recommendations

### Get Recommended Workers

GET /recommend/{task_id}

---

## Assignment

### Assign Task

POST /assign/{task_id}

---

## Completion

### Complete Task

POST /complete/{task_id}

---

# Technology Stack

## Frontend

* HTML
* CSS
* JavaScript
* Bootstrap 5

## Backend

* FastAPI
* SQLAlchemy

## Database

* PostgreSQL

## Machine Learning

* Scikit-Learn
* TF-IDF
* Logistic Regression
* Joblib

---

# Folder Structure

smart-task-marketplace/

├── backend/

│   ├── app/

│   │   ├── models/

│   │   ├── routes/

│   │   ├── schemas/

│   │   ├── services/

│   │   └── database/

│   ├── ml/

│   └── main.py

│

├── frontend/

│   ├── dashboard.html

│   ├── tasks.html

│   ├── workers.html

│   ├── recommendations.html

│   └── js/

│

└── README.md

---

# How To Run

## Clone Repository

git clone <repository-url>

cd smart-task-marketplace

---

## Backend Setup

cd backend

python -m venv .venv

.venv\Scripts\activate

pip install -r requirements.txt

uvicorn main:app --reload

Backend URL:

http://127.0.0.1:8000

Swagger Documentation:

http://127.0.0.1:8000/docs

---

## Frontend Setup

Open frontend files using:

* VS Code Live Server

OR

* Any local web server

Dashboard:

dashboard.html

---

# Screenshots

## Dashboard

![Dashboard](screenshots/dashboard.png)

---

## Tasks Page

![Tasks](screenshots/tasks.png)

---

## Workers Page

![Workers](screenshots/workers.png)

---

## Recommendations

![Recommendations](screenshots/recommendations.png)

---

## API Documentation

![Swagger](screenshots/swagger.png)

# Future Enhancements

* JWT Authentication
* Role-Based Access Control
* Real-Time Notifications
* Advanced Recommendation Models
* Worker Availability Tracking
* Cloud Deployment
* Analytics Dashboard
* Task Deadlines and Priorities

---

# Learning Outcomes

Through this project I gained practical experience in:

* Machine Learning Integration
* FastAPI Development
* PostgreSQL Database Design
* SQLAlchemy ORM
* REST API Development
* Recommendation Systems
* Full-Stack Application Development
* Software Architecture and Service Layer Design

---

# Author

Developed as an AI-powered full-stack project to explore Machine Learning integration with modern backend systems and recommendation engines.
