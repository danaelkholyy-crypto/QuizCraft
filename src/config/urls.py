from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import include, path

from . import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('quiz/', include('quizzes.urls')),
    path('questions/', include('question_bank.urls')),

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='login.html'
        ),
        name='login'
    ),

    path(
        'dashboard/',
        views.dashboard_redirect,
        name='dashboard_redirect'
    ),

    path(
    'logout/',
    auth_views.LogoutView.as_view(),
    name='logout'
),
]