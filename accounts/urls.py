from django.urls import path
from django.contrib.auth.views import (LoginView, LogoutView)
from .views import LoginView

urlpatterns = [
    path('login/', LoginView.as_view(), name='user_login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]
