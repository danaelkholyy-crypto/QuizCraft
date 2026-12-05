from django.conf import settings
from django.db import models

from question_bank.models import Course, Question


class QuizAttempt(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )

    score = models.PositiveIntegerField(default=0)
    total_questions = models.PositiveIntegerField(default=10)
    date_taken = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.username} - {self.score}%"


class QuizAnswer(models.Model):
    attempt = models.ForeignKey(
        QuizAttempt,
        on_delete=models.CASCADE,
        related_name='answers'
    )

    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE
    )

    selected_answer = models.CharField(max_length=1)

    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.question} - {self.selected_answer}"