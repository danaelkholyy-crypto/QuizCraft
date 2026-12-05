Feature: Start a random 10-question quiz

  Scenario: Start a quiz when enough published questions exist
    Given the course "Agile Software Engineering" has 12 published questions for week 6
    When the student starts a quiz for "Agile Software Engineering" week 6
    Then the quiz contains exactly 10 questions
    And every question in the quiz is published

  Scenario: Do not start a quiz when there are fewer than 10 published questions
    Given the course "Agile Software Engineering" has 8 published questions for week 6
    When the student starts a quiz for "Agile Software Engineering" week 6
    Then the quiz is not started
    And the student sees a message that there are not enough questions

  Scenario: Draft and rejected questions never appear in a quiz
    Given the course "Agile Software Engineering" has 10 published questions for week 6
    And the same course and week also has 3 draft questions and 2 rejected questions
    When the student starts a quiz for "Agile Software Engineering" week 6
    Then the quiz contains exactly 10 questions
    And none of the questions is a draft or rejected

  Scenario: Quiz contains questions from the selected week only
    Given the course "Agile Software Engineering" has 10 published questions for week 6
    And the course also has 5 published questions for week 7
    When the student starts a quiz for "Agile Software Engineering" week 6
    Then the quiz contains exactly 10 questions
    And every question belongs to week 6

  Scenario: Only students can start a quiz
    Given a teaching assistant account exists
    When the teaching assistant starts a quiz for "Agile Software Engineering" week 6
    Then the quiz is not started
    And the student sees a message that only students can take quizzes