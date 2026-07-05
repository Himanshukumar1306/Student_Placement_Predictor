# Student Placement Predictor 🎓

An end-to-end Machine Learning web application designed to evaluate a student's campus placement probability based on core academic performance indicators, soft skills, technical proficiency, and program dedication. 

The system trains a **Random Forest Classifier** on student attributes and serves real-time binary classifications through a containerized **Flask** micro-service with a beautiful, premium, responsive front-end UI.

## Live Deployment 🌐

The application is deployed and accessible live at:
👉 **[Student Placement Predictor](https://student-placement-predictor-7yjw.onrender.com/)**

---

## Features & Academic Indicators

The model uses the following features to evaluate placement status:
1. **Cumulative GPA (Max 10.0)** - Core academic rating indicator.
2. **Communication Skills (0 - 10)** - Evaluation of soft skills and presentation.
3. **Resume Rating (0 - 10)** - Metric indicating CV strength, project experience, and formatting.
4. **Coding Score (0 - 10)** - Evaluation of technical/coding capabilities.
5. **Placement Attendance (%)** - Attendance at placement training sessions and pre-placement talks (reflects dedication).

---

## Project Structure

```text
├── static/
│   ├── css/
│   │   └── style.css          # Modern, responsive design system stylesheet
│   └── js/
│       └── script.js          # Asynchronous form submission and UI state handler
├── templates/
│   └── index.html             # UI layout and form structures
├── app.py                     # Flask server with REST API endpoint
├── generate_dataset.py        # Python script to generate synthetic student dataset
├── train.py                   # Model training and serialization script
├── test_app.py                # Automated Flask API and router unit tests
├── requirements.txt           # Python library dependencies
├── Dockerfile                 # Docker configuration for containerization
├── docker-compose.yml         # Docker-compose configuration mapping services
├── render.yaml                # Render Blueprint deployment configuration
└── README.md                  # Project documentation
```
