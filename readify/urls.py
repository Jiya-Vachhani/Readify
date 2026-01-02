"""
URL configuration for readify project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),

    path('browse/', views.browse, name='browse'),
    path('read/<int:story_id>/', views.read_story, name='read_story'),

    path('writer/dashboard/', views.writer_dashboard, name='writer_dashboard'),
    path('writer/create/', views.create_story, name='create_story'),
    path('writer/add/<int:story_id>/', views.add_chapter, name='add_chapter'),
]
