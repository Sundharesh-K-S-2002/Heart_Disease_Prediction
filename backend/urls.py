from django.urls import path
from .views import *

urlpatterns = [
    path("",index,name="index"),
    path("login/",login_page,name="login"),
    path("signup/",signup_page,name="signup"),
    path("heart_page/", heart_page, name="predict_heart"),
    path("dashboard/",dashboard,name="dashboard"),
     
]
