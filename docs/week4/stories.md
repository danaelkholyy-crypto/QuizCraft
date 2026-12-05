# Practice Quiz Bank — User Stories
**Team:** QuizCraft  
**Product Owner:** Jessica Mosad | **Scrum Master:** Marina Emad      
**Project:** Practice Quiz Bank  
**Course:** SET 312 — Agile Software Engineering  
**Backlog version:** Week 4

## Product vision
Help students practise course topics using reliable multiple-choice questions that are reviewed before publication, delivered in short random quizzes, and supported by clear explanations and topic-based history.

## Scope and assumptions
- User roles follow the project brief: **Student**, **Question Author (TA)**, and **Reviewer (Instructor)**.
- The MVP is limited to MCQ authoring, instructor review/publication, random 10-question quizzes, scores, explanations, and topic history.
- Questions are tagged with a course and week/topic.
- The system uses test/demo accounts and invented question content.
- Authentication, timed quizzes, recommendations, and analytics are not included in the MVP unless the team later prioritises them.

## Technology stack
- Backend: Python and Django
- Version Control: Git and GitHub
- CI/CD: GitHub Actions
- Project Management: Jira
- Testing: Django Tests and Gherkin

## Backlog (16 user stories)
Story IDs are the Jira issue keys (project key SCRUM).

### Epic 1 — Author Questions (TA)

#### SCRUM-5 — Create a question
**As a** TA, **I want** to create a multiple-choice question with a question text and answer options, **so that** I can add practice material to the bank.

**Priority:** Must | **Story points:** 3

*Acceptance criteria*
- Given I am acting as a TA, When I submit a valid question, Then the system saves it as a draft.
- Given I am creating a question, When I submit it, Then the system requires question text and four answer options.
- Given a question has four options, When I submit it, Then exactly one option must be marked as correct.
- Given a required field is missing, When I submit the question, Then the system displays a validation message and does not save it.

#### SCRUM-6 — Tag a question
**As a** TA, **I want** to tag each question with a course and week/topic, **so that** students can practise the material they are studying.

**Priority:** Must | **Story points:** 2
*Acceptance criteria*
- Given a question has no course or week/topic, When the TA submits it for review, Then the system prevents submission.
- Given the TA selects a course and week/topic, When the question is saved, Then the selected tags are stored.
- Given a question has saved tags, When the TA views the question, Then the course and week/topic are displayed


#### SCRUM-7 — Add an explanation
**As a** TA, **I want** to add an explanation for the correct answer, **so that** students can understand why it is correct.

**Priority:** Must | **Story points:** 2

**Acceptance criteria**
- The TA can enter an explanation while creating or editing a draft.
- The explanation is saved with the question.
- A question cannot be submitted for review until its explanation is provided.

#### SCRUM-8 — Edit a draft question
**As a** TA, **I want** to edit my draft questions, **so that** I can correct or improve them before review.

**Priority:** Must | **Story points:** 2

**Acceptance criteria**
- The TA can update the text, options, correct option, explanation, course, and week/topic of a draft.
- Saving changes updates the draft.
- Published questions are not editable through the draft-edit action.

#### SCRUM-9 — Submit a question for review
**As a** TA, **I want** to submit a completed draft for instructor review, **so that** it can be checked before students see it.

**Priority:** Must | **Story points:** 2

**Acceptance criteria**
- Only a complete draft can be submitted.
- After submission, its status changes from Draft to Pending Review.
- The submitted question appears in the instructor's review queue.

#### SCRUM-20 — Filter question bank by course and week (TA)
**As a** TA, **I want** to filter my questions by course and week/topic, **so that** I can manage the right set of questions efficiently.

**Priority:** Should | **Story points:** 2

**Acceptance criteria**
- The TA can filter questions by course and week/topic.
- The result list shows each question's status.
- Clearing the filters restores the full list available to that TA.

### Epic 2 — Review & Publish (Instructor)

#### SCRUM-10 — View pending questions
**As an** instructor, **I want** to view questions waiting for review, **so that** I can check the material before publication.

**Priority:** Must | **Story points:** 2

**Acceptance criteria**
- The instructor can see all questions with Pending Review status.
- Each item shows its question text, options, correct option, explanation, course, and week/topic.
- Draft and already published questions are not shown in the pending-review list.

#### SCRUM-11 — Approve and publish a question
**As an** instructor, **I want** to approve a pending question, **so that** it becomes available to students.

**Priority:** Must | **Story points:** 3

**Acceptance criteria**
- Only a pending question can be approved.
- Approval changes the question status to Published.
- A published question becomes eligible for student quizzes.
- The question's course, week/topic, options, correct answer, and explanation remain available.

#### SCRUM-12 — Reject a question with feedback
**As an** instructor, **I want** to reject a question and provide feedback, **so that** the TA knows what must be fixed.

**Priority:** Must | **Story points:** 2

**Acceptance criteria**
- Only a pending question can be rejected.
- The instructor must enter rejection feedback.
- The status changes to Rejected and the feedback is visible to the TA.
- A rejected question is not available in student quizzes.

### Epic 3 — Take a Quiz (Student)

#### SCRUM-13 — Browse available courses and topics
**As a** student, **I want** to browse available courses and their week/topics, **so that** I can choose what to practise.

**Priority:** Must | **Story points:** 3

**Acceptance criteria**
- The student can see courses that have published questions.
- The student can see week/topic tags available within a course.
- A course/topic with no published questions is not offered as an available quiz choice.

#### SCRUM-14 — Start a random 10-question quiz
**As a** student, **I want** to start a random quiz of 10 questions for a selected course/topic, **so that** I can test my understanding.

**Priority:** Must | **Story points:** 5

**Acceptance criteria**
- The quiz contains exactly 10 questions when at least 10 eligible questions exist.
- Questions are selected only from the selected course/topic and only if their status is Published.
- If fewer than 10 eligible questions exist, the system explains that there are not enough questions and does not start an incomplete quiz.
- The quiz selection is stored for the attempt.

#### SCRUM-15 — Prevent repeated questions within a quiz
**As a** student, **I want** each question to appear only once in a quiz, **so that** I do not answer the same question twice in one attempt.

**Priority:** Must | **Story points:** 3

**Acceptance criteria**
- No question ID appears more than once in a single quiz attempt.
- The system selects 10 distinct published questions when at least 10 are available.
- A new attempt may select a different random set.

#### SCRUM-16 — Submit quiz answers
**As a** student, **I want** to submit my selected answers, **so that** the system can calculate my result.

**Priority:** Must | **Story points:** 3

**Acceptance criteria**
- The student can select one option for each question.
- The student can submit the attempt.
- The system records the selected answers and prevents accidental duplicate submission of the same attempt.
- Unanswered questions are treated as incorrect when calculating the score.

#### SCRUM-17 — Calculate and display the score
**As a** student, **I want** to see my quiz score after submission, **so that** I know how well I performed.

**Priority:** Must | **Story points:** 3

**Acceptance criteria**
- The score is calculated as (number of correct answers ÷ total questions) × 100.
- The displayed percentage is rounded to the nearest whole percent.
- The result shows the number correct, total questions, and percentage.
- The score is calculated by the system, not supplied by the student.

### Epic 4 — Learn & Track (Student)

#### SCRUM-18 — Review explanations
**As a** student, **I want** to see the correct answer and its explanation after submitting a quiz, **so that** I can learn from my mistakes.

**Priority:** Must | **Story points:** 3

**Acceptance criteria**
- After submission, each question shows the student's selected answer and the correct answer.
- The explanation saved by the TA is displayed.
- Explanations are not revealed before the quiz is submitted.

#### SCRUM-19 — View quiz history by topic
**As a** student, **I want** to view my previous quiz attempts grouped by course/week/topic, **so that** I can track my practice history.

**Priority:** Must | **Story points:** 5

**Acceptance criteria**
- Each completed attempt is saved with its date, course, week/topic, and score.
- The student can view previous attempts grouped or filtered by topic.
- A history entry opens the attempt result and its explanations.

## INVEST check
We go through each story against INVEST when we refine the backlog. The acceptance criteria are written so every line can become a test. SCRUM-14 and SCRUM-19 are the biggest stories, so if either one looks too big for a Sprint we split it.

## Definition of Ready
A story is ready when its user/value statement is clear, acceptance criteria are agreed, dependencies are identified, and the team can estimate it.

## Definition of Done
A story is done when its code is merged through a reviewed pull request, acceptance criteria pass, relevant unit/BDD tests pass, the CI workflow (tests and linter) is green, and the feature is demonstrated in the Sprint Review.
