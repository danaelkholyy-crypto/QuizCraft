from django.contrib import admin

from .models import QuizAnswer, QuizAttempt

admin.site.register(QuizAttempt)
admin.site.register(QuizAnswer)