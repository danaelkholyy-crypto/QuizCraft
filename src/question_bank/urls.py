from django.urls import path

from . import views

urlpatterns = [
    path('add/', views.add_question, name='add_question'),
    path('review/', views.review_questions, name='review_questions'),
    path(
        'review/<int:question_id>/',
        views.update_question_status,
        name='update_question_status'
    ),
    path('dashboard/', views.ta_dashboard, name='ta_dashboard'),
    path('instructor-dashboard/', views.instructor_dashboard, name='instructor_dashboard'),
]