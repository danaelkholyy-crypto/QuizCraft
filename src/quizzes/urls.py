from django.urls import path

from . import views

urlpatterns = [
    path('course/<int:course_id>/', views.quiz_view, name='quiz'),
    path('result/<int:attempt_id>/', views.quiz_result, name='quiz_result'),
    path('dashboard/', views.student_dashboard, name='dashboard'),
    path('history/', views.quiz_history, name='quiz_history'),
    path('profile/', views.student_profile, name='student_profile'),
    path('edit-profile/', views.edit_profile, name='edit_profile'),
    path('course/<int:course_id>/history/', views.course_history, name='course_history'),
]