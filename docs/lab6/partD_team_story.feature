Feature: Start a random 10-question quiz
  As a student
  I want to start a random quiz of 10 questions for a course and week
  So that I can test my understanding of that topic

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
