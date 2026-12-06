# QuizCraft

QuizCraft is a practice quiz bank for university courses. Teaching Assistants (TAs) create multiple-choice questions, instructors review and publish them, and students take random quizzes containing 10 questions.

After each quiz, students receive their scores along with explanations for every answer. They can also track their quiz history by topic.

This project is developed for the **SET 312 Agile Software Engineering** team project (Idea 5: Practice Quiz Bank).

## Live Application

**Public Application URL:**  
https://danaelkholy.pythonanywhere.com

## Team Members

- Dana Khaled — Developer
- Shahd Mohamed — Developer
- Jana Afify — Product Owner
- Marina Emad — Scrum Master

## Tech Stack

- Backend: Python and Django
- Version Control: Git and GitHub
- CI/CD: GitHub Actions
- Project Management: Jira
- Testing: Django Automated Tests and Gherkin (Behave)

## Main Features

- TAs can create multiple-choice questions.
- Instructors can review, approve, and reject questions.
- Students can take random 10-question quizzes.
- Students can view their quiz scores and answer explanations.
- Students can track their quiz history by topic.
- Quizzes include published questions only.

## Project Links

- GitHub Repository: https://github.com/danaelkholyy-crypto/QuizCraft
- Jira Board: https://danaelkholyy.atlassian.net/jira/software/projects/SCRUM/boards/1/backlog
- Live Application: https://danaelkholy.pythonanywhere.com

## Documentation

- [Definition of Done](docs/definition-of-done.md)
- [Sprint 4 Retrospective](docs/sprint-4-retro.md)
- [User Feedback](docs/user-feedback.md)
- [AI Usage Log](docs/ai-log.md)
- [User Stories](docs/week4/stories.md)
- [Estimation](docs/week4/estimation.md)
- [Sprint Forecast](docs/week4/forecast.md)

## Project Status

- Django application implemented and deployed.
- Automated Django tests added and passing.
- Five Gherkin scenarios implemented and passing.
- GitHub Actions CI pipeline configured.
- Jira backlog contains 16 user stories.
- Project documentation completed.
- Version 1.0 released.

## How to Run Locally

1. Clone the repository:

   ```bash
   git clone https://github.com/danaelkholyy-crypto/QuizCraft.git
   ```

2. Navigate to the project folder:

   ```bash
   cd QuizCraft
   ```

3. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   ```

   Windows:

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

4. Install the required packages:

   ```bash
   pip install -r src/requirements.txt
   ```

5. Navigate to the Django project:

   ```bash
   cd src
   ```

6. Apply database migrations:

   ```bash
   python manage.py migrate
   ```

7. Start the development server:

   ```bash
   python manage.py runserver
   ```

8. Open the application at:

   http://127.0.0.1:8000/

## How to Test

Run the Django automated tests:

```bash
python manage.py test
```

Run the QuizCraft Gherkin scenarios from the repository root:

```bash
behave lab6/quizcraft_features
```

GitHub Actions is configured to automatically run the project's CI checks.
