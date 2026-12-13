from django.urls import path
from .views import mainView, loginView, logoutView, taskView

urlpatterns = [
    path("", mainView, name="main"),
    path("login/", loginView, name="login"),
    path("logout/", logoutView, name="logout"),
    path("task/<int:task_id>/", taskView, name="task"),
]