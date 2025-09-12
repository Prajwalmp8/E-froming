from django.urls import path
from .import views

urlpatterns = [
    path('index',views.index,name='index'),
    path('product',views.product,name='product'),
    path('contact',views.contact,name='contact'),
    path('blog',views.blog,name='blog'),
    path('about',views.about,name='about'),
    path('login',views.login,name='login'),
    path('reg',views.reg,name='reg'),
    path('adminlogin',views.adminlogin,name='adminlogin'),
    
    
]
