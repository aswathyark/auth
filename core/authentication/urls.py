from django.contrib import admin
from django.urls import path
from .views import *
urlpatterns = [
    
    path('',home),
    path('login/', login_page),    # Login page
    path('register/', register_page)
]