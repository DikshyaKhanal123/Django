from django.urls import path
from . import views

urlpatterns = [
    path('test/', views.test, name = 'test'),
    path('login/', views.login_user, name= 'login'),
    path('signup/', views.signup_user, name='signup'),
]