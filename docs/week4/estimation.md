# Practice Quiz Bank — Estimation
**Team:** QuizCraft  
**Method:** Fibonacci-style story points, estimated relative to a reference story

## 1. How we estimate
These are our initial estimates for the backlog. We will review them with the whole team at Sprint Planning and change any number the team disagrees with.

We estimate effort, complexity and uncertainty, not hours. We use SCRUM-6 (tagging a question, 2 points) as our reference story and compare every other story against it.

- **1 point:** tiny, obvious change.
- **2 points:** small change with little logic.
- **3 points:** several fields or a simple workflow.
- **5 points:** several steps, saving data, or non-trivial logic.
- **8 points:** too big or too uncertain. We split it before it goes into a Sprint.

## 2. Estimates

| ID | Story | Priority | Points | Why |
|---|---|---|---:|---|
| SCRUM-5 | Create a question | Must | 3 | Form validation, four options, one correct option, saved as draft. |
| SCRUM-6 | Tag a question | Must | 2 | Course and week/topic fields, simple validation. |
| SCRUM-7 | Add an explanation | Must | 2 | One extra required field. |
| SCRUM-8 | Edit a draft question | Must | 2 | Reuses the question form, only allowed while it is a draft. |
| SCRUM-9 | Submit for review | Must | 2 | Status change and adding it to the review queue. |
| SCRUM-10 | View pending questions | Must | 2 | List filtered by status. |
| SCRUM-11 | Approve and publish | Must | 3 | Status rule, and the question becomes available to quizzes. |
| SCRUM-12 | Reject with feedback | Must | 2 | Status change, feedback is required and visible to the TA. |
| SCRUM-13 | Browse courses/topics | Must | 3 | Only show courses and topics that have published questions. |
| SCRUM-14 | Start random 10-question quiz | Must | 5 | Filtering, random pick, exactly 10, and the "not enough questions" case. |
| SCRUM-15 | No repeated questions | Must | 3 | Distinct question IDs in each attempt. |
| SCRUM-16 | Submit answers | Must | 3 | Save the answers, block double submission, unanswered counts as wrong. |
| SCRUM-17 | Calculate and show score | Must | 3 | Compare answers, percentage, rounding. |
| SCRUM-18 | Review explanations | Must | 3 | Result screen with chosen answer, correct answer and explanation. |
| SCRUM-19 | Quiz history by topic | Must | 5 | Save every attempt and filter by course and topic. |
| SCRUM-20 | Filter TA question bank | Should | 2 | Filter by course, week/topic and status. |

**Total: 45 points.**

## 3. Assumptions
- The app is a Java backend with a REST API and a React frontend. All stories assume one shared data model for questions and attempts.
- We use seeded demo accounts for Student, TA and Instructor instead of a full login system, unless the instructor asks for one.
- A quiz is for one course and one week/topic at a time.
- A quiz only starts if there are at least 10 published questions for that topic.
- If the Java/React setup takes longer than expected, we re-estimate after Sprint 1.

## 4. How we will review the estimates (Planning Poker at Sprint Planning)
1. The scrum Master reads the story and its acceptance criteria out loud.
2. Ask about edge cases and dependencies.
3. Everyone picks a card privately, then we reveal together.
4. The highest and lowest estimates explain their reasoning.
5. Vote again until we agree.
6. Put the agreed number in Jira and update this file if it changed.
