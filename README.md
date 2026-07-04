# AI Interviewer with Model Cascading

## Overview

AI Interviewer is a web-based application that intelligently routes user queries to different Large Language Models (LLMs) using Model Cascading.

Simple questions are answered by a lightweight model for faster responses, while complex technical questions are answered by a more powerful model for better accuracy.

---

## Features

- Model Cascading
- Automatic Question Classification
- Fast Model for Simple Questions
- Powerful Model for Complex Questions
- Displays Selected Model
- Displays Question Type
- Displays Response Time
- Flask Backend
- HTML, CSS & JavaScript Frontend
- Groq API Integration

---

## Tech Stack

- Python
- Flask
- HTML
- CSS
- JavaScript
- Groq API
- Git
- GitHub

---

## Models Used

| Question Type | Model |
|--------------|---------------------------|
| Simple | llama-3.1-8b-instant |
| Complex | llama-3.3-70b-versatile |

---

## Project Structure

```
AI-Interviewer-Model-Cascading
│
├── backend
├── data
├── forntend
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/Tejashwini59/AI-Interviewer-Model-Cascading.git
```

Move into the project

```bash
cd AI-Interviewer-Model-Cascading
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file inside the `backend` folder:

```
GROQ_API_KEY=your_api_key_here
```

Run the backend

```bash
cd backend
python app.py
```

Open `frontend/index.html` in your browser.

---

## Model Cascading Workflow

```
User Question
       │
       ▼
Question Classifier
       │
 ┌─────┴─────┐
 │           │
Simple    Complex
 │           │
 ▼           ▼
Fast      Powerful
Model      Model
 │           │
 └─────┬─────┘
       ▼
Response to User
```

---

## Future Improvements

- AI-based Question Classification
- Voice Interview
- Resume Upload
- Interview Report Generation
- Database Integration
- Authentication

---

## Author

**Tejashwini R**

AI & Python Developer
