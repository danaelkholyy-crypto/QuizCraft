# Practice Quiz Bank — Sprint Forecast
**Team:** QuizCraft

## 1. Basis
- 16 stories, 45 points in total (see estimation.md).
- Sprint 0 is setup and planning, so no story points are forecast for it. Sprints 1 to 4 are one week each.
- Sprints 1 to 3 cover all the MVP stories, as the brief requires. Sprint 4 is for fixes from user feedback, the one "Should" story and the release.
- This is a forecast, not a promise. We re-plan at the start of each Sprint using the team's real capacity and the points we actually finished in the last one.

## 2. Forecast

| Sprint | Goal | Stories | Points |
|---|---|---|---:|
| 0 — Setup (Week 7) | Vision, Definition of Done, roles, repo, Jira, backlog and story map. | Setup work only | — |
| 1 — Walking skeleton (Week 8) | A TA can create, tag, explain, edit and submit a question for review (one story per member, CI running). | SCRUM-5, SCRUM-6, SCRUM-7, SCRUM-8, SCRUM-9 | 11 |
| 2 — Review and start a quiz (Week 9) | The instructor can publish or reject questions, and a student can browse topics and start a 10-question quiz. App deployed, at least 5 Gherkin scenarios passing. | SCRUM-10, SCRUM-11, SCRUM-12, SCRUM-13, SCRUM-14 | 15 |
| 3 — MVP and feedback (Week 10) | Student finishes a quiz with no repeats, sees the score, explanations and history. All MVP stories done, feedback from at least 3 users. | SCRUM-15, SCRUM-16, SCRUM-17, SCRUM-18, SCRUM-19 | 17 |
| 4 — Improve and release (Week 11) | Fixes from feedback, TA filtering, final retrospective and release v1.0. | SCRUM-20, plus feedback fixes | 2+ |

**Total: 45 points.**

Sprint 3 is the heaviest. If it looks too much at planning, SCRUM-15 moves to Sprint 2 because it shares the selection logic with SCRUM-14 (Sprint 2 becomes 18, Sprint 3 becomes 14).

## 3. MVP line
Everything except SCRUM-20 is above the MVP line. The full journey the demo must show:
1. TA creates and tags a question and adds an explanation.
2. TA submits it for review.
3. Instructor publishes it, or rejects it with feedback.
4. Student picks a course and week and starts a random 10-question quiz made only of published questions.
5. No question appears twice in the quiz.
6. Student submits and sees the rounded score.
7. Student reviews the correct answers and explanations.
8. Student opens their attempt history by topic.

## 4. Capacity
- At Sprint Planning we check who is available and what other deadlines people have, and only pull in what we believe we can finish.
- After Sprint 1 we use the finished points as a first velocity number. One Sprint is not a reliable average yet.
- If we fall behind, lower-priority work moves later and the MVP journey stays protected.
- If we finish early, we spend the time on tests, error messages and the README before adding anything new.

## 5. Risks
- **Fewer than 10 published questions:** we seed at least 10 test questions for one topic before every demo.
- **Repeated question in a quiz:** test uniqueness by question ID.
- **Wrong rounding:** a quiz is always 10 questions, so the score is always a multiple of 10 and the rounding rule is never exercised. We make the quiz size a parameter in the scoring function and unit-test it with other sizes (for example 3 and 8 questions).
- **Unpublished questions in a quiz:** test that Draft, Pending Review and Rejected questions never appear.
- **Wrong history:** check that every attempt is saved with the right course, topic, date and score.
- **React and Java not talking to each other:** agree on the API format early and get one request working end to end in Sprint 1.

## 6. After each Sprint
At the Sprint Review we write down: planned points, completed points (accepted stories only), what was not finished and why, new risks, and any change to the backlog order or the next forecast.
