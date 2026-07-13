from django.urls import path 
from . import views

app_name = "blog_app"

urlpatterns =[
    path('', views.BlogHomeView.as_view(), name='blog_home'),
    path('detaile/<slug:slug>',views.PostDetailView.as_view() , name='detaile_page'),
    path('posts',views.Posts , name='posts'),
    path('category/<int:pk>',views.category , name='category_page'),
    path('search',views.search , name='search'),
    path('contact',views.contactus , name='contact'),
    path('like/<slug:slug>/<int:pk>',views.Like , name='like'),
    path('about/', views.AboutView.as_view(), name='about'),


]