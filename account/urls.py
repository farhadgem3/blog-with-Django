from django.urls import path 
from . import views

app_name = "account"

urlpatterns =[
    path('login/', views.my_login_view , name="login"),
    path('logout', views.my_logout_view , name="logout"),
    path('register', views.register_view , name="register"),
    path('edite_info', views.Edite_info , name="edite_info"),
]