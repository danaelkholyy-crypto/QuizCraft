from django.contrib import admin
from .models import QuizAttempt, QuizAnswer

admin.site.register(QuizAttempt)
admin.site.register(QuizAnswer)