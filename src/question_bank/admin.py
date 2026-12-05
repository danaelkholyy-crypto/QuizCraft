from django.contrib import admin

from .models import Course, Question

admin.site.register(Course)
admin.site.register(Question)