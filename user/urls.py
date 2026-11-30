from django.contrib import admin
from django.urls import path
from user.views import JoyView

urlpatterns = [
    path('check', JoyView.as_view())
    
]
